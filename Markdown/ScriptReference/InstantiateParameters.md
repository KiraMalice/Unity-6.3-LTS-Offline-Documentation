---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InstantiateParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InstantiateParameters.html"
source_sha256: d4280accdf97e2e32f69f19fe362e707c4eb1bb8015c1bd694020b7d7eb2c345
---

# InstantiateParameters

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Parameters for Object.Instantiate and Object.InstantiateAsync.

This structure is used in [Object.Instantiate](Object.Instantiate.md) and [Object.InstantiateAsync](Object.InstantiateAsync.md) in order to provide maximum flexibility in the parameters you provide.
It has the added benefit of unifying the meaning of the parameters in both methods.  
  
The behaviour of the different parameter combinations is:

- **Default**: The instance will have the same local position and rotation as the original, it won't have a parent and it will be in the active scene.
- `worldSpace`: The instance will have the same world position and rotation as the original.
- **Default, method takes position and rotation**: Sets those values to the transform of the instance in local space.
- `worldSpace`
  **, method takes position and rotation**: Sets those values to the transform of the instance in world space.
- `parent`: The instance will be a child of `parent` and will have the same local position and rotation as the original.
- `parent` **and** `worldSpace`: The instance will be a child of `parent` and will have the same world position and rotation as the original.
- `parent`
  **, method takes position and rotation**: The instance will be a child of `parent` and the values will be set as local.
- `parent` **and** `worldSpace`**, method takes position and rotation**: The instance will be a child of `parent` and the values will be set as world space.
- `scene` **and any combination of position, rotation and** `worldSpace`: The same behaviour as that combination, but the instance will be in `scene`.
- `scene` **and** `parent`: `scene` will be ignored because child objects are always in the same scene as the `parent`.

### Properties

| Property | Description |
| --- | --- |
| [originalImmutable](InstantiateParameters-originalImmutable.md) | It tells the InstantiateAsync if it's safe to do the serialization step async. |
| [parent](InstantiateParameters-parent.md) | The desired parent. |
| [scene](InstantiateParameters-scene.md) | The desired scene. |
| [worldSpace](InstantiateParameters-worldSpace.md) | Choose between world space or local space. |
