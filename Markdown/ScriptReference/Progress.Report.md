---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Report.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Report.html"
source_sha256: 70c23a4d5d436fc783093c7ea273b38d71573f2c403a03c52143125b110c6cd5
---

# [Progress](Progress.md).Report

## Declaration

```csharp
public static void Report(int id,
float progress);
```

## Declaration

```csharp
public static void Report(int id,
float progress,
string description);
```

## Declaration

```csharp
public static void Report(int id,
int currentStep,
int totalSteps);
```

## Declaration

```csharp
public static void Report(int id,
int currentStep,
int totalSteps,
string description);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |
| progress | A new progress value between 0 and 1. |
| description | An updated description of the progress indicator. If the the progress status has not changed, or you do not set a description, this is null. To clear the current progress description, pass an empty string such as *""*. |
| currentStep | An updated current step. |
| totalSteps | An updated total number of steps, from start to finish. |

### Description

Reports a running progress indicator's current status.

When you report in steps, you can set the label for the steps with [Progress.SetStepLabel](Progress.SetStepLabel.md).
Note: Changes are applied on the next application tick unless you call this function from the main thread using a synchronous progress indicator (see [Synchronous](Progress.Options.Synchronous.md)).  
  
Additional resources: [Progress.Report](Progress.Report.md), [Progress.GetProgress](Progress.GetProgress.md), [Progress.GetDescription](Progress.GetDescription.md), [Progress.SetDescription](Progress.SetDescription.md).
