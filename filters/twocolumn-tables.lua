-- Convert Pandoc Table blocks in two-column LaTeX output from longtable into
-- tabularx using \linewidth, while preserving AGU citeproc disambiguation inside
-- table cells via an in-memory pandoc.utils.citeproc(tmp) pass.
-- Leave tables inside single-column Appendices (after any #sec-app-* heading) as native
-- Pandoc longtables so multi-page tables split cleanly across pages.

local function has_class(el, target)
  local classes = el.attr and el.attr.classes or {}
  for _, c in ipairs(classes) do
    if c == target then
      return true
    end
  end
  return false
end

local function is_xref_id(id)
  return id:match("^fig%-") or id:match("^tbl%-") or id:match("^sec%-") or id:match("^eq%-")
end

local function table_stats(tbl)
  local ncols = #tbl.colspecs
  local col_max = {}
  for i = 1, ncols do col_max[i] = 0 end
  local total_chars = 0
  local function scan_rows(rows)
    if not rows then return end
    for _, row in ipairs(rows) do
      for i, cell in ipairs(row.cells or {}) do
        local s = pandoc.utils.stringify(cell.contents or {})
        local len = #s
        total_chars = total_chars + len
        if i <= ncols and len > col_max[i] then
          col_max[i] = len
        end
      end
    end
  end
  if tbl.head then scan_rows(tbl.head.rows) end
  for _, body in ipairs(tbl.bodies or {}) do scan_rows(body.body) end
  return col_max, total_chars
end

local function make_col_spec(tbl, col_max)
  local ncols = #tbl.colspecs
  local specs = {}
  for i = 1, ncols do
    local ml = col_max[i] or 0
    if i == 1 and ncols >= 3 and ml <= 10 then
      table.insert(specs, "l")
    elseif i < ncols and ncols >= 4 and ml <= 25 then
      table.insert(specs, ">{\\raggedright\\arraybackslash}p{0.15\\linewidth}")
    elseif i == 1 and ncols >= 3 then
      table.insert(specs, ">{\\raggedright\\arraybackslash}p{0.19\\linewidth}")
    elseif i < ncols and ncols >= 4 and ml <= 65 then
      table.insert(specs, ">{\\raggedright\\arraybackslash}p{0.22\\linewidth}")
    else
      table.insert(specs, ">{\\raggedright\\arraybackslash}X")
    end
  end
  return table.concat(specs, " ")
end

local function cell_to_latex(cell)
  local blocks = cell.contents or {}
  if #blocks == 0 then
    return ""
  end
  local doc = pandoc.Pandoc(blocks)
  local tex = pandoc.write(doc, "latex")
  tex = tex:gsub("^%s+", ""):gsub("%s+$", "")
  tex = tex:gsub("\n+", " ")
  return tex
end

local function is_wide_table(tbl)
  local ncols = #tbl.colspecs
  if has_class(tbl, "wide") then
    return true
  elseif has_class(tbl, "narrow") then
    return false
  end
  return ncols >= 4
end

local function render_tabularx(tbl, orig_tbl)
  local ncols = #tbl.colspecs
  if ncols == 0 then
    return nil
  end

  local col_max, total_chars = table_stats(tbl)
  local col_spec = make_col_spec(tbl, col_max)
  local wide = is_wide_table(orig_tbl or tbl)
  local lines = {}
  if wide then
    table.insert(lines, "\\begin{table*}")
  end
  if wide and total_chars >= 1400 then
    table.insert(lines, "\\footnotesize")
    table.insert(lines, "\\setlength{\\tabcolsep}{4.5pt}")
  else
    table.insert(lines, "\\small")
  end
  table.insert(lines, string.format("\\begin{tabularx}{\\linewidth}{%s}", col_spec))
  table.insert(lines, "\\toprule")

  if tbl.head and tbl.head.rows then
    for _, row in ipairs(tbl.head.rows) do
      local cells = {}
      for _, cell in ipairs(row.cells) do
        table.insert(cells, "\\textbf{" .. cell_to_latex(cell) .. "}")
      end
      table.insert(lines, table.concat(cells, " & ") .. " \\\\")
    end
    if #tbl.head.rows > 0 then
      table.insert(lines, "\\midrule")
    end
  end

  for _, body in ipairs(tbl.bodies or {}) do
    for _, row in ipairs(body.body or {}) do
      local cells = {}
      for _, cell in ipairs(row.cells) do
        table.insert(cells, cell_to_latex(cell))
      end
      table.insert(lines, table.concat(cells, " & ") .. " \\\\")
    end
  end

  table.insert(lines, "\\bottomrule")
  table.insert(lines, "\\end{tabularx}")
  if wide then
    table.insert(lines, "\\end{table*}")
  end

  return pandoc.RawBlock("latex", table.concat(lines, "\n"))
end

local function author_verify_div(el)
  if not has_class(el, "author-verify") then
    return nil
  end
  if FORMAT:match("latex") then
    local out = pandoc.List()
    out:insert(pandoc.RawBlock("latex", "\\begin{authorverifybox}"))
    for _, b in ipairs(el.content) do
      out:insert(b)
    end
    out:insert(pandoc.RawBlock("latex", "\\end{authorverifybox}"))
    return out
  elseif FORMAT:match("html") then
    local prefix = pandoc.Strong({pandoc.Str("[AUTHOR VERIFICATION REQUIRED]")})
    if #el.content > 0 and (el.content[1].t == "Para" or el.content[1].t == "Plain") then
      table.insert(el.content[1].content, 1, pandoc.Space())
      table.insert(el.content[1].content, 1, prefix)
    else
      table.insert(el.content, 1, pandoc.Para({prefix}))
    end
    return el
  end
  return nil
end

function Pandoc(doc)
  if not FORMAT:match("latex") then
    return doc:walk({ Div = author_verify_div })
  end

  -- Clone document and strip Quarto cross-refs before running in-memory citeproc
  -- so @citekeys inside table cells receive full-document AGU disambiguation.
  local tmp = doc:walk({
    Cite = function(c)
      if c.citations and #c.citations > 0 and is_xref_id(c.citations[1].id) then
        return pandoc.Str(c.citations[1].id)
      end
      return nil
    end
  })
  local ok, resolved = pcall(pandoc.utils.citeproc, tmp)
  local resolved_tables = {}
  if ok and resolved then
    resolved:walk({
      traverse = "topdown",
      Table = function(t)
        table.insert(resolved_tables, t)
        return nil
      end
    })
  end

  local tbl_idx = 0
  local in_appendix = false
  return doc:walk({
    traverse = "topdown",
    Header = function(el)
      if el.identifier and el.identifier:match("^sec%-app%-") then
        in_appendix = true
      end
      return nil
    end,
    Div = author_verify_div,
    Table = function(tbl)
      tbl_idx = tbl_idx + 1
      if in_appendix then
        return nil
      end
      local src = resolved_tables[tbl_idx] or tbl
      return render_tabularx(src, tbl)
    end
  })
end
