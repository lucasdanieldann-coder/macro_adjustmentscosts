models = {
  'model5_psi0_no_adjustment_cost',
  'model5_psi2_book_appendix',
  'model5_psi6_table_calibration',
  'model5_psi10_high_adjustment_cost'
};
labels = models;

for m = 1:length(models)
  model_name = models{m};
  label = labels{m};
  results_path = [model_name '/Output/' model_name '_results.mat'];
  load(results_path);
  outdir = ['../data/' label];
  mkdir(outdir);

  names = cellstr(M_.endo_names);
  steady = oo_.steady_state;
  fid = fopen([outdir '/steady_state.csv'], 'w');
  fprintf(fid, 'variable,steady_state\n');
  for i = 1:length(names)
    fprintf(fid, '%s,%.12g\n', names{i}, steady(i));
  end
  fclose(fid);

  fields = fieldnames(oo_.irfs);
  fid = fopen([outdir '/irfs.csv'], 'w');
  fprintf(fid, 'period,variable,shock,response\n');
  for j = 1:length(fields)
    field = fields{j};
    response = oo_.irfs.(field);
    parts = strsplit(field, '_');
    varname = parts{1};
    shock = strjoin(parts(2:end), '_');
    for t = 1:length(response)
      fprintf(fid, '%d,%s,%s,%.12g\n', t, varname, shock, response(t));
    end
  end
  fclose(fid);
end
