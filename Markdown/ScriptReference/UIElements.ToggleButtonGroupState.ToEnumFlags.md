---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ToggleButtonGroupState.ToEnumFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ToggleButtonGroupState.ToEnumFlags.html"
source_sha256: 9e8b9cdaf073f980fb3c757a5da6dafe85792dfd1c1d8db55a8a6f551f59c6fc
---

# [ToggleButtonGroupState](UIElements.ToggleButtonGroupState.md).ToEnumFlags

## Declaration

```csharp
public static T ToEnumFlags(UIElements.ToggleButtonGroupState options,
bool acceptsLengthMismatch);
```

### Parameters

| Parameter | Description |
| --- | --- |
| options | The option set to be synced against. |
| acceptsLengthMismatch | The ability to synchronize two option sets of different sizes. |

### Returns

**T**
A flag enum type.

### Description

Synchronizes the internal data with the ToggleButtonGroupState from a FlagsAttribute.
