---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorToolContext-overridesDefaultSelection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorToolContext-overridesDefaultSelection.html"
source_sha256: d94da3c9889e56b897d99471b1e9d3143771d36494ea8f9fa158ea69055473c8
---

# [EditorToolContext](EditorTools.EditorToolContext.md).overridesDefaultSelection

## Declaration

```csharp
public bool overridesDefaultSelection;
```

### Description

Defines if the context is overriding the scene selection.

Set this property to true to allow the current [EditorToolContext](EditorTools.EditorToolContext.md) to take over the regular selection in the scene. This prevents to automatically exit the context when clicking in empty places or other game objects. The default value is false.
