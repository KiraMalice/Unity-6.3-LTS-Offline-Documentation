---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GameObjectRecorder.BindComponentsOfType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GameObjectRecorder.BindComponentsOfType.html"
source_sha256: 05c084bf21ded1a1fc7ea23dea715c17a68b7dbee8003b229b98ac47960cb29e
---

# [GameObjectRecorder](Animations.GameObjectRecorder.md).BindComponentsOfType

## Declaration

```csharp
public void BindComponentsOfType(GameObject target,
bool recursive);
```

## Declaration

```csharp
public void BindComponentsOfType(GameObject target,
Type componentType,
bool recursive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | [root](Animations.GameObjectRecorder-root.md) or any of its children. |
| recursive | Binds also the **target**'s children transform properties when set to `true`. |
| componentType | Type of the component. |

### Description

Adds bindings for all the properties of the first component of type **T** found in **target**, and also for all the **target**'s children if **recursive** is `true`.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;

public class BindComponentScript : MonoBehaviour
{
    void Start()
    {
        var recorder = new GameObjectRecorder(gameObject);

        // Add bindings for all the properties of the Transform and BoxCollider components.
        recorder.BindComponentsOfType<Transform>(gameObject, false);
        recorder.BindComponentsOfType<BoxCollider>(gameObject, false);
    }
}
```

It is also possible to use the non-generic method, in which case `typeof()` will get the Type of the component.  
  
This example gets exactly the same result as the example above:

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;

public class BindComponentNonGenericScript : MonoBehaviour
{
    void Start()
    {
        var recorder = new GameObjectRecorder(gameObject);

        recorder.BindComponentsOfType(gameObject, typeof(Transform), false);
        recorder.BindComponentsOfType(gameObject, typeof(BoxCollider), false);
    }
}
```
