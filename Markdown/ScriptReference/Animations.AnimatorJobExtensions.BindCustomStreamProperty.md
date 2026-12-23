---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.BindCustomStreamProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.BindCustomStreamProperty.html"
source_sha256: 0aff5489a64bc965262ad0493db091b6fd4471ccf38cc2eb3fa3312b2debba4b
---

# [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).BindCustomStreamProperty

## Declaration

```csharp
public static Animations.PropertyStreamHandle BindCustomStreamProperty(Animator animator,
string property,
Animations.CustomStreamPropertyType type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The [Animator](Animator.md) instance that calls this method. |
| name | The name of the property. |
| type | The type of property to create (float, integer or boolean). |

### Returns

**PropertyStreamHandle**
Returns the PropertyStreamHandle that represents the new binding.

### Description

Create a custom property in the [AnimationStream](Animations.AnimationStream.md) to pass extra data to downstream animation jobs in your graph. Custom properties created in the [AnimationStream](Animations.AnimationStream.md) do not exist in the scene.

You can create custom properties in the [AnimationStream](Animations.AnimationStream.md) that do not exist in the scene. This can be useful when you want to communicate extra data to downstream animation jobs in your graph.
