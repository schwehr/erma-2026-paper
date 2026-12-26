-- Convert Pandoc Table blocks in LaTeX output from longtable (unsupported in
-- \twocolumn) into tabularx using \linewidth.
-- For wide tables (>= 4 columns or .wide class), wrap in \begin{table*}...\end{table*}
-- so Quarto's FloatRefTarget detects _quarto.modules.patterns.latex_table_star,
-- strips the inner wrapper, and sets figEnv = "table*".

local function make_col_spec(ncols)
  local specs = {}
  for i = 1, ncols do
    if i == 1 and ncols >= 3 then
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
  local classes = tbl.attr and tbl.attr.classes or {}
  for _, c in ipairs(classes) do
    if c == "wide" then
      return true
    elseif c == "narrow" then
      return false
    end
  end
  return ncols >= 4
end

function Table(tbl)
  if not FORMAT:match("latex") then
    return nil
  end

  local ncols = #tbl.colspecs
  if ncols == 0 then
    return nil
  end

  local col_spec = make_col_spec(ncols)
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
