---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.ApplyRulesIfGraphicsAPIAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.ApplyRulesIfGraphicsAPIAttribute.html"
source_sha256: 9cd896ab4408c0fedc255e649fab6aedf35ca9ecbf94d17b2c724de1a551897c
---

# ApplyRulesIfGraphicsAPIAttribute

class in
UnityEditor.ShaderKeywordFilter

/

Inherits from:[ShaderKeywordFilter.GraphicsAPIConstraintAttribute](ShaderKeywordFilter.GraphicsAPIConstraintAttribute.md)

## Declaration

```csharp

```

### Description

Enable or disable shader keyword filter attributes based on the graphics API.

If you use this attribute, Unity enables [filter attributes](ShaderKeywordFilter.FilterAttribute.md) if the current build target matches any of the `graphicsDeviceTypes`.  
  
 The following example builds only variants including the `VulkanVariant` keyword if you build for the Vulkan graphics API.

```csharp
using UnityEditor.ShaderKeywordFilter;

[ApplyRulesIfGraphicsAPI(GraphicsDeviceType.Vulkan)]
[SelectIf(true, keywordNames: "VulkanVariant")]
bool forceVulkanVariant;
```

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [ApplyRulesIfGraphicsAPIAttribute](ShaderKeywordFilter.ApplyRulesIfGraphicsAPIAttribute-ctor.md) | Enable or disable shader keyword filter attributes based on the graphics API. |

### Inherited Members
