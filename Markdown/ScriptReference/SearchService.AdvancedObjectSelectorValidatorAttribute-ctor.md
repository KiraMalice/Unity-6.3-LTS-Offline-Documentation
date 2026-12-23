---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.AdvancedObjectSelectorValidatorAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.AdvancedObjectSelectorValidatorAttribute-ctor.html"
source_sha256: 1318c25fc86dc1bcbfa8a58d9a56546e4d701f1da645b12d4d71ff21bf334dff
---

# AdvancedObjectSelectorValidatorAttribute Constructor

## Declaration

```csharp
public AdvancedObjectSelectorValidatorAttribute(string id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | A unique identifier for this advanced object selector validator. |

### Description

Registers a method to act as an advanced object selector validator.

A unique identifier is required when registering a custom advanced object selector validator. If the identifier is not unique, the advanced object selector validator is not registered and a warning is displayed in the console. The same identifier must be used by the attribute [AdvancedObjectSelectorAttribute](SearchService.AdvancedObjectSelectorAttribute.md) to properly register an advanced object selector.
