---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-fontStyle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-fontStyle.html"
source_sha256: 0708f9a0902a3cabb00f81074745614190dbb5a57bb62fd4288a30445bb7124c
---

# [GUIStyle](GUIStyle.md).fontStyle

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public FontStyle fontStyle;
```

### Description

The font style to use (for dynamic fonts).

If this is set to a value other then normal, the font style set in the font importer is overriden with a custom style.
This is only supported for fonts set to use dynamic font rendering. Other fonts will always render in normal style.
