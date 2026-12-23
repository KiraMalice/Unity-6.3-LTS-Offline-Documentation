---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ToggleButtonGroupState.GetActiveOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ToggleButtonGroupState.GetActiveOptions.html"
source_sha256: dd5450790f3c8d249da99f7f11fbc5e3e45de1784e88955894beeaf75916edbe
---

# [ToggleButtonGroupState](UIElements.ToggleButtonGroupState.md).GetActiveOptions

## Declaration

```csharp
public Span<int> GetActiveOptions(Span<int> activeOptionsIndices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| activeOptionsIndices | A Span of type integers with the allocated size to hold the number of active indices. |

### Description

Retrieves a Span of integers containing the active options as indices.

```csharp
 public void HandleActiveOptions()
 {
     var value = myToggleButtonGroup.value;
     var options = value.GetActiveOptions(stackalloc int[value.length]);
     foreach (option in options)
     {
         // handle option
     }
 }
```
