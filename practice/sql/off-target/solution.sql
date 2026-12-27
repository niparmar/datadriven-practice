select model_id,mdl_name,date(train_at) as train_date
, accuracy, abs(accuracy - 0.95) as accuracy_gap, 
NTILE(10) OVER (ORDER BY ABS(accuracy - 0.95) ASC, model_id ASC) as tenth
from ml_models where date(train_at) BETWEEN '2026-01-01' and '2026-04-04'  and accuracy BETWEEN 0 AND 1 and accuracy is not null and train_at is not null
