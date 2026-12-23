---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.GetSpatializerFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.GetSpatializerFloat.html"
source_sha256: 8a4d268868e085e84a8efc7c39ec9f4159d9450e655c34d8dc4d9da4f65dd2d4
---

# [AudioSource](AudioSource.md).GetSpatializerFloat

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public bool GetSpatializerFloat(int index,
out float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Zero-based index of user-defined parameter to be read. |
| value | Return value of the user-defined parameter that is read. |

### Returns

**bool**
True, if the parameter could be read.

### Description

Reads a user-defined parameter of a custom spatializer effect that is attached to an AudioSource.

Since this is for internal use in custom inspectors controlling custom spatializer effects implemented as native audio plugins, it is up to the spatializer to perform necessary clipping on the UI and native sides through the setparameter/getparameter callbacks of the native audio plugin.
