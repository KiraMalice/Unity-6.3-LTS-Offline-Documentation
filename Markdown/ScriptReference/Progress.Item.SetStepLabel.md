---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Item.SetStepLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Item.SetStepLabel.html"
source_sha256: 957a858e5dd1c1d8fec493098291744c9a4632065a4424c854c361be77449123
---

# [Progress.Item](Progress.Item.md).SetStepLabel

## Declaration

```csharp
public void SetStepLabel(string label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | The steps label. |

### Description

Sets the label that displays the progress indicator's steps.

This label displays a progress indicator's reported steps. For example, a progress indicator that reports "Jobs" might display "11/25 Jobs" and a progress reporting "Assets" might display "8/20 Assets". To report progress in steps, use [Progress.Item.Report](Progress.Item.Report.md) with the steps variant.  
  
Additional resources: [Progress.Item.stepLabel](Progress.Item-stepLabel.md), [Progress.Item.currentStep](Progress.Item-currentStep.md), [Progress.Item.totalSteps](Progress.Item-totalSteps.md), [Progress.SetStepLabel](Progress.SetStepLabel.md), [Progress.GetStepLabel](Progress.GetStepLabel.md).
