---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneHandle.html"
source_sha256: 1305f17e48df405e5e6f5ba525e00c9139c9605acab10a1ff117e02a783acf25
---

# SceneHandle

struct in
UnityEngine.SceneManagement

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Handle to a scene. This is a wrapper around an EntityId.

### Static Properties

| Property | Description |
| --- | --- |
| [None](SceneManagement.SceneHandle.None.md) | The default value of a SceneHandle that is empty. |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](SceneManagement.SceneHandle.Equals.md) | Test two SceneHandle for equality. |
| [GetHashCode](SceneManagement.SceneHandle.GetHashCode.md) | The hash code of the SceneHandle from the EntityId it wraps. |
| [ToString](SceneManagement.SceneHandle.ToString.md) | Returns a string representing the EntityId wrapped by the SceneHandle. |

### Operators

| Operator | Description |
| --- | --- |
| [int](SceneManagement.SceneHandle-operator_SceneHandle.md) | Implicitly convert a SceneHandle to int, for backward compatibility. |
| [operator !=](SceneManagement.SceneHandle-operator_ne.md) | Test two SceneHandle for inequality. |
| [operator ==](SceneManagement.SceneHandle-operator_eq.md) | Test two SceneHandle for equality. |
| [SceneHandle](SceneManagement.SceneHandle-operator_int.md) | Implicitly convert a int to SceneHandle, for backward compatibility. |
| [SceneHandle](SceneManagement.SceneHandle-operator_uint.md) | Implicitly convert a uint to SceneHandle, for backward compatibility. |
| [uint](SceneManagement.SceneHandle-operator_SceneHandle.md) | Implicitly convert a SceneHandle to uint, for backward compatibility. |
