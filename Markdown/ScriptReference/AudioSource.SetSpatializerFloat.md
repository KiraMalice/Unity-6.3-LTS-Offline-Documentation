---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.SetSpatializerFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.SetSpatializerFloat.html"
source_sha256: ab32509b0ae43bfbabd1a033dcd7ec0de89d8186cf26a3b732c5fa97e13c412f
---

# [AudioSource](AudioSource.md).SetSpatializerFloat

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public bool SetSpatializerFloat(int index,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Zero-based index of user-defined parameter to be set. |
| value | New value of the user-defined parameter. |

### Returns

**bool**
True, if the parameter could be set.

### Description

Sets a user-defined parameter of a custom spatializer effect that is attached to an AudioSource.

Since this is for internal use in custom inspectors controlling custom spatializer effects implemented as native audio plugins, it is up to the spatializer to perform necessary clipping on the UI and native sides through the setparameter/getparameter callbacks of the native audio plugin.
