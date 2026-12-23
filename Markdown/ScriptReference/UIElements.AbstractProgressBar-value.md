---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.AbstractProgressBar-value.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.AbstractProgressBar-value.html"
source_sha256: a6e068d4f932ec7e4a4f271b061de9ff4ffdf4d92a8d226d9ce4505d24024a3e
---

# [AbstractProgressBar](UIElements.AbstractProgressBar.md).value

## Declaration

```csharp
public float value;
```

### Description

Sets the progress value. The value is clamped between lowValue and highValue.

The progress percentage is calculated as `100 * (value - lowValue) / (highValue - lowValue)`.
  
  
If the value has changed, dispatches an ChangeEvent\_1 of type float.
