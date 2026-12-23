---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility-activePlayModeTint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility-activePlayModeTint.html"
source_sha256: cb548878b4a6b1d3b19f4eeb58cc01faed691c39de09ac38bf1feb385d09823b
---

# [EditorUtility](EditorUtility.md).activePlayModeTint

## Declaration

```csharp
public static Color activePlayModeTint;
```

### Description

The tint color that is currently applied the editor UI.

Returns [Color.white](Color-white.md) when in Edit Mode, and the user-configured Play Mode tint color when in Play Mode.
Multiply this color against your custom editor UI colors to make them visually consistent with the standard Unity editor UI.
