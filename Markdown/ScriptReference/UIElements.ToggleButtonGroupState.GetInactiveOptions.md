---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ToggleButtonGroupState.GetInactiveOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ToggleButtonGroupState.GetInactiveOptions.html"
source_sha256: e42d3c74495c5d0bab6ab4821438ed9ef4f64363d3e994ad680bea510223a888
---

# [ToggleButtonGroupState](UIElements.ToggleButtonGroupState.md).GetInactiveOptions

## Declaration

```csharp
public Span<int> GetInactiveOptions(Span<int> inactiveOptionsIndices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inactiveOptionsIndices | A Span of type integers with the allocated size to hold the number of inactive indices. |

### Description

Retrieves a Span of integers containing the inactive options as indices.

```csharp
 public void HandleInactiveOptions()
 {
     var value = myToggleButtonGroup.value;
     var options = value.GetInactiveOptions(stackalloc int[value.length]);
     foreach (option in options)
     {
         // handle option
     }
 }
```
