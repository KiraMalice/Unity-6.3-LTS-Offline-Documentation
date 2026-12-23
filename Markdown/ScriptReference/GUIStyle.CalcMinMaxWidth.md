---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle.CalcMinMaxWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle.CalcMinMaxWidth.html"
source_sha256: 12956df33a64595a1548cfeac82bf658cbf38a1917e2484b645ad95b07088dec
---

# [GUIStyle](GUIStyle.md).CalcMinMaxWidth

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public void CalcMinMaxWidth(GUIContent content,
out float minWidth,
out float maxWidth);
```

### Description

Calculate the minimum and maximum widths for this style rendered with `content`.

Used by [GUILayout](GUILayout.md) to handle word-wrapping elements correctly.
