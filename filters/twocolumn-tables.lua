-- Convert Pandoc Table blocks in LaTeX output from longtable (unsupported in
-- \twocolumn) into tabularx using \linewidth.
-- For wide tables (>= 4 columns or .wide class), wrap in \begin{table*}...\end{table*}
-- so Quarto's FloatRefTarget detects _quarto.modules.patterns.latex_table_star,
-- strips the inner wrapper, and sets figEnv = "table*".

local function has_class(el, target)
  local classes = el.attr and el.attr.classes or {}
  for _, c in ipairs(classes) do
    if c == target then
      return true
    end
  end
  return false
end

local function make_col_spec(ncols, wrap_first)
  local specs = {}
  for i = 1, ncols do
    if i == 1 and ncols >= 3 and not wrap_first then
      table.insert(specs, "l")
    else
      table.insert(specs, "X")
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

function Div(el)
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

function Table(tbl)
  if not FORMAT:match("latex") then
    return nil
  end
  if has_class(tbl, "long") then
    return nil
  end

  local ncols = #tbl.colspecs
  if ncols == 0 then
    return nil
  end

  local col_spec = make_col_spec(ncols, has_class(tbl, "wrap-first"))
  local lines = {}
  local wide = is_wide_table(tbl)
  if wide then
    table.insert(lines, "\\begin{table*}")
  end
  table.insert(lines, "\\small")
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
