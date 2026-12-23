---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.GetCurrentStep.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.GetCurrentStep.html"
source_sha256: de802d6589f194521b05e117677d8418fc43c01e5d279b51981817e0369ce058
---

# [Progress](Progress.md).GetCurrentStep

## Declaration

```csharp
public static int GetCurrentStep(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |

### Returns

**int**
The current step.

### Description

Gets the current step for a progress indicator.

Returns -1 if the indicator is not set to report progress in steps. To set the type of steps that the progress window displays, use [Progress.SetStepLabel](Progress.SetStepLabel.md).  
  
Additional resources: [Progress.Report](Progress.Report.md), [Progress.GetTotalSteps](Progress.GetTotalSteps.md), [Progress.GetStepLabel](Progress.GetStepLabel.md), [Progress.SetStepLabel](Progress.SetStepLabel.md).
