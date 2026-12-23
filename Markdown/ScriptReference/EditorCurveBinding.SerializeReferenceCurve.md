---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorCurveBinding.SerializeReferenceCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorCurveBinding.SerializeReferenceCurve.html"
source_sha256: 1792a05a2218a693334c4477adf11effc67a78da3d8d97434ec3faf3c40fdd4a
---

# [EditorCurveBinding](EditorCurveBinding.md).SerializeReferenceCurve

## Declaration

```csharp
public static EditorCurveBinding SerializeReferenceCurve(string inPath,
Type inType,
long refID,
string inPropertyName,
bool isPPtr,
bool isDiscrete);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inPath | The transform path to the object to animate. |
| inType | The type of the MonoBehaviour managing the [SerializeReference](SerializeReference.md) instance to animate. |
| refID | The reference id of the SerializeReference instance to animate. Additional resources: [ManagedReferenceUtility.GetManagedReferenceIdForObject](Serialization.ManagedReferenceUtility.GetManagedReferenceIdForObject.md). |
| inPropertyName | The name of the property to animate on the object. |
| isPPtr | If true, the binding represents an object reference curve. |
| isDiscrete | If true, the binding represents a discrete value curve. Enabled by default if %%isPPtr%% is true. |

### Returns

**EditorCurveBinding**
The new [EditorCurveBinding](EditorCurveBinding.md).

### Description

Creates a preconfigured binding for a curve that points to a [SerializeReference](SerializeReference.md) instance field.

Fields on objects referenced with SerializeReference can be animated when the host object is derived from [MonoBehaviour](MonoBehaviour.md). The animation binding to the referenced object will be based on the reference id instead of the property path, which makes it possible to correctly resolve the animation even when there are changes in the path leading to the referenced object. For example, if the object is referenced from within an array, the animation is retained even if the position of the object within the array changes.
