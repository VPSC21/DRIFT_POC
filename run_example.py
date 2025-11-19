from basic_drift_no_torch import predict_alert

text = "All approvals completed successfully | No emergency changes | After-hours approvals stable at 1%"
res = predict_alert(
    text,
    skipped_approvals_delta=0.0,
    emergency_without_CAB_count=0,
    after_hours_critical_delta=1.0
)
print(res)
