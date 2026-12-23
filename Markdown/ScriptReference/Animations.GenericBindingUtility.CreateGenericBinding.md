---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GenericBindingUtility.CreateGenericBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GenericBindingUtility.CreateGenericBinding.html"
source_sha256: 6de72ddfd03e660b546f7817e66e151ecb8425f328ce10282706f8206c1ed270
---

# [GenericBindingUtility](Animations.GenericBindingUtility.md).CreateGenericBinding

## Declaration

```csharp
public static bool CreateGenericBinding(Object targetObject,
string property,
GameObject root,
bool isObjectReference,
out Animations.GenericBinding genericBinding);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetObject | The target [GameObject](GameObject.md) to extract the bindings from. |
| property | The name of the property. |
| root | A [GameObject](GameObject.md) ancestor of targetObject. Use the ancestor to locate the targetObject within a transform hierarchy. |
| genericBinding | Returns the [GenericBinding](Animations.GenericBinding.md) representing the property on the GameObject to animate. |
| isObjectReference | Specifies whether the property is an object reference. If you do not identify the property correctly, the method fails. Set this parameter to True if the property references an object. Set to False if the property is a float or an integer. |

### Returns

**bool**
Returns True if the operation is successful, otherwise False.

### Description

Retrieves the [GenericBinding](Animations.GenericBinding.md) that represents a specific property associated with a GameObject or one of its components.
