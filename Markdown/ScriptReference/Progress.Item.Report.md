---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Item.Report.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Item.Report.html"
source_sha256: f9993410205ca2f74f998f86a62c9ee4f62516595559ae8e3d086e4cf735ce61
---

# [Progress.Item](Progress.Item.md).Report

## Declaration

```csharp
public void Report(float newProgress);
```

## Declaration

```csharp
public void Report(float newProgress,
string newDescription);
```

## Declaration

```csharp
public void Report(int newCurrentStep,
int newTotalSteps);
```

## Declaration

```csharp
public void Report(int newCurrentStep,
int newTotalSteps,
string newDescription);
```

### Parameters

| Parameter | Description |
| --- | --- |
| newProgress | A new progress value between 0 and 1. |
| newDescription | An updated description of the progress indicator. If the the progress status has not changed, or you do not set a description, this is null. To clear the current progress description, pass an empty string such as *""*. |
| newCurrentStep | An updated current step. |
| newTotalSteps | An updated total number of steps. |

### Description

Reports the progress indicator's current status.

When you report in steps, you can set the label for the steps with [Progress.Item.SetStepLabel](Progress.Item.SetStepLabel.md).
Note: Changes are applied on the next application tick unless you call this function from the main thread using a synchronous progress indicator (see [Synchronous](Progress.Options.Synchronous.md)).  
  
Additional resources: [Progress.Report](Progress.Report.md), [Progress.Item.progress](Progress.Item-progress.md), [Progress.Item.description](Progress.Item-description.md), [Progress.Item.SetDescription](Progress.Item.SetDescription.md).
