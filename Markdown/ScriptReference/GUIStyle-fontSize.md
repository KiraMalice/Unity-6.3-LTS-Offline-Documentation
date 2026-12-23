---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-fontSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-fontSize.html"
source_sha256: eb775c152e9869c357b958fd58e201fcc24073f97cb665d67e5539f8f7ab519a
---

# [GUIStyle](GUIStyle.md).fontSize

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public int fontSize;
```

### Description

The font size to use (for dynamic fonts).

If this is set to a non-zero value, the font size specified in the font importer is overriden with a custom size.
This is only supported for fonts set to use dynamic font rendering. Other fonts will always use the default font size.
