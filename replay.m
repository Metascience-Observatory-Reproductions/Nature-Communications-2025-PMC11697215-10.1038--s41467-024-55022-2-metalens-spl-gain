% Regenerate two columns of the SPL gain table (Source Data 3, Figure 5E-F) in MATLAB / GNU Octave.
% rng('default') is the Mersenne Twister seeded 5489; Octave loads the same state from a file.
% value = 13 + 3 * rand;  '100 kHz' = draws 37-45 (1-based), '120 kHz' = draws 22-30.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
u = rand(45, 1);

pub100 = [15.08449, 13.9513, 15.85067, 13.10334, 14.31623, 14.14468, 15.29655, 15.3856, 13.56062]';
pub120 = [13.10714, 15.54739, 15.80198, 15.03621, 15.27322, 15.2294, 14.17668, 14.96643, 13.51356]';
g100 = 13 + 3 * u(37:45);
g120 = 13 + 3 * u(22:30);

k100 = abs(pub100 - g100) <= 5e-6 + 1e-12;      % half a unit of the 5th decimal
k120 = abs(pub120 - g120) <= 5e-6 + 1e-12;
fprintf('100 kHz: %d of %d cells reproduced\n', nnz(k100), numel(k100));
fprintf('120 kHz: %d of %d cells reproduced\n', nnz(k120), numel(k120));
fprintf('\n%d of %d cells reproduced at the printed precision (13 + 3 * rand, seed 5489).\n', nnz(k100) + nnz(k120), numel(k100) + numel(k120));
