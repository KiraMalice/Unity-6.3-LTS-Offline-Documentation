---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.GetTotalSteps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.GetTotalSteps.html"
source_sha256: 44825e14762a4ac8895450eb27eca868d94a7008282cd358170bee6d07a34ee1
---

# [Progress](Progress.md).GetTotalSteps

## Declaration

```csharp
public static int GetTotalSteps(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |

### Returns

**int**
The number of steps.

### Description

Gets the total number of steps, from start to finish, for a progress indicator.

Returns -1 if you don't use steps to report progress on this indicator. To set the type of steps that the progress window displays, use [Progress.SetStepLabel](Progress.SetStepLabel.md).  
  
Additional resources: [Progress.Report](Progress.Report.md), [Progress.GetCurrentStep](Progress.GetCurrentStep.md), [Progress.GetStepLabel](Progress.GetStepLabel.md), [Progress.SetStepLabel](Progress.SetStepLabel.md).
