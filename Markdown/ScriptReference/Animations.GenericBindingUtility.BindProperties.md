---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GenericBindingUtility.BindProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GenericBindingUtility.BindProperties.html"
source_sha256: 2c0cd7cc24264aeb7c9aff8f8e8e05f99549d7a830213795c4b06b41b231199a
---

# [GenericBindingUtility](Animations.GenericBindingUtility.md).BindProperties

## Declaration

```csharp
Obsolete 


public static void BindProperties(GameObject rootGameObject,
NativeArray<GenericBinding> genericBindings,
out NativeArray<BoundProperty> floatProperties,
out NativeArray<BoundProperty> discreteProperties,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rootGameObject | The root GameObject. |
| genericBindings | The list of [GenericBinding](Animations.GenericBinding.md) to bind. See [GenericBindingUtility.GetAnimatableBindings](Animations.GenericBindingUtility.GetAnimatableBindings.md), [GenericBindingUtility.GetCurveBindings](Animations.GenericBindingUtility.GetCurveBindings.md). |
| floatProperties | Returns the list of float bound properties for all valid generic binding. If there is an invalid binding, this param returns [BoundProperty.Null](Animations.BoundProperty.Null.md). |
| discreteProperties | Returns the list of discrete bound properties for all valid generic bindings. If there is an invalid binding, this param returns [BoundProperty.Null](Animations.BoundProperty.Null.md) |
| allocator | Allocator for allocating NativeArray memory. |

### Description

Retrieves the list of [BoundProperty](Animations.BoundProperty.md) defined by the list of [GenericBinding](Animations.GenericBinding.md).

BoundProperty allocates resources that must be unallocated. See [GenericBindingUtility.UnbindProperties](Animations.GenericBindingUtility.UnbindProperties.md).  
  
This method throws an ArgumentException if the genericBindings NativeArray is not created.
