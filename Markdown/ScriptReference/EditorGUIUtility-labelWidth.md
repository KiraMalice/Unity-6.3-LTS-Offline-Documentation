---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility-labelWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility-labelWidth.html"
source_sha256: c7c23b00d3891b56c5774bf85e0ca38d7551e0fdc286a054dabe52d038e9874c
---

# [EditorGUIUtility](EditorGUIUtility.md).labelWidth

## Declaration

```csharp
public static float labelWidth;
```

### Description

The width in pixels reserved for labels of Editor GUI controls.

Editor GUI controls have a certain width allocated for labels. This width can be changed by setting labelWidth to a different value. Setting it to 0 will reset the label width to the default value. The default value can vary, for example depending on the width of the Inspector window.
