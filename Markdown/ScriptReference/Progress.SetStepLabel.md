---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.SetStepLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.SetStepLabel.html"
source_sha256: 3e8929f74ecfa80d60c0e90d6d9c727e13271bf1797154f5da5cf87e5e3b1f97
---

# [Progress](Progress.md).SetStepLabel

## Declaration

```csharp
public static void SetStepLabel(int id,
string label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |
| label | The steps label. |

### Description

Sets the label that displays a progress indicator's steps.

This label displays a progress indicator's reported steps. For example, a progress indicator that reports "Jobs" might display "11/25 Jobs" and a progress reporting "Assets" might display "8/20 Assets". To report progress in steps, use [Progress.Report](Progress.Report.md) with the steps variant.  
  
Additional resources: [Progress.GetStepLabel](Progress.GetStepLabel.md), [Progress.GetCurrentStep](Progress.GetCurrentStep.md), [Progress.GetTotalSteps](Progress.GetTotalSteps.md), [Progress.Item.stepLabel](Progress.Item-stepLabel.md), [Progress.Item.SetStepLabel](Progress.Item.SetStepLabel.md).
