---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorToolContextAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorToolContextAttribute-ctor.html"
source_sha256: 103226e025c625f9f5ec86c89f89baeca9fe0bccc77bdc2d9cd6e8b91e584272
---

# EditorToolContextAttribute Constructor

## Declaration

```csharp
public EditorToolContextAttribute(string displayName,
Type targetType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| displayName | The name to display in menus. |
| targetType | Set to the type that this tool can edit. Set to null if the tool is not a [Component](Component.md) tool. |

### Description

Registers an [EditorToolContext](EditorTools.EditorToolContext.md) as either a global tool context or a [Component](Component.md) tool context.
