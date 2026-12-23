---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Categorization.ElementInfoAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Categorization.ElementInfoAttribute.html"
source_sha256: b7a6c8afe777fc17f314ad15bdd9b06ac96056fc5335ab3c9cb15ca72185f6e3
---

# ElementInfoAttribute

class in
UnityEngine.Categorization

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provide a information to order and categorize at element level (in a category).

Element will be sorted in the category using first the Order property, and if equals, using then the Name.  
  
See also [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) for usage example.  
  
See also [CategoryInfoAttribute](Categorization.CategoryInfoAttribute.md).

### Properties

| Property | Description |
| --- | --- |
| [Name](Categorization.ElementInfoAttribute.Name.md) | The name to use for this element. |
| [Order](Categorization.ElementInfoAttribute.Order.md) | The position this element should take in the parent category. |
