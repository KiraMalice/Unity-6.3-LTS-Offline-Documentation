---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility-wideMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility-wideMode.html"
source_sha256: 2f5503b4018ae5635b513bc2b8aecd1dec4266a4291cc98a9d1095decdc0b700
---

# [EditorGUIUtility](EditorGUIUtility.md).wideMode

## Declaration

```csharp
public static bool wideMode;
```

### Description

Is the Editor GUI currently in wide mode?

Wide mode is a mode for Editor GUI where the controls for structs such as Vector3 and Rect are inlined so they take up less vertical space. For example, in wide mode a Vector3Field takes up one line height instead of two, and a RectField takes up two line heights instead of three.  
  
When creating your own multi-line controls, you can query wideMode and make the layout of your control follow the same logic.
