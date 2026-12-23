---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.MixedValueScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.MixedValueScope-ctor.html"
source_sha256: c93777e356125a177e1c263f2d64b4f0419c4a0f3a2d2281e7154d633d8dc3bc
---

# EditorGUI.MixedValueScope Constructor

## Declaration

```csharp
public EditorGUI.MixedValueScope(bool newMixedValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| newMixedValue | When you set this value to `true`, each control inside the group can show a dash (-) if selected objects have different values. |

### Description

Creates a new [MixedValueScope](EditorGUI.MixedValueScope.md) that determines the start of the group of mixed value controls.

Additional resources: [EditorGUI.showMixedValue](EditorGUI-showMixedValue.md).
