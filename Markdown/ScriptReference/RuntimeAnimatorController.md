---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimeAnimatorController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimeAnimatorController.html"
source_sha256: 2ebcd8587ba6ad9cad38676e810e8006ca6f9e76ad4c38397f8fb88e4417aa4c
---

# RuntimeAnimatorController

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

A representation of the Animator Controller, optimized for runtime.

At runtime, Unity replaces the [AnimatorController](Animations.AnimatorController.md) class with this optimized runtime class. Access to Editor functions, such as modifying the structure of an Animator Controller, are restricted.  
  
This optimized class provides the following different ways to access and modify an Animator Controller at runtime:

- Store the reference of an Animator Controller so you can replace the Animator Controller of an [Animator](Animator.md). This is useful for modifiying the structure of an Animator Controller at runtime. Use [Animator.runtimeAnimatorController](Animator-runtimeAnimatorController.md) to access the controller to be replaced.
- Create an [AnimatorOverrideController](AnimatorOverrideController.md) that you can use to override the Animation Clips associated with an Animator Controller. This is more efficient than replacing a controller because only the clips are updated. The Animator Override Controller is based on the Runtime Animator Controller that initializes it. Additional resources: [AnimatorOverrideController.runtimeAnimatorController](AnimatorOverrideController-runtimeAnimatorController.md).

The following example demonstrates how to spawn GameObjects at runtime. Each GameObject is animated with different Animator Controllers.

```csharp
// This script spawns random zombie prefabs at runtime. The Animator component for
// each zombie is assigned a different Animator Controller based on the zombie type.

using UnityEngine;

public class RandomZombieSpawner : MonoBehaviour
{
    // The prefab of the zombie Game Object containing an Animator component.
    public GameObject zombiePrefab;

    // Store the references to the Animator Controllers for the different zombie types that can be spawned
    public RuntimeAnimatorController standardZombieAnimator;
    public RuntimeAnimatorController bigZombieAnimator;
    public RuntimeAnimatorController smallZombieAnimator;

    void Start()
    {
        for (var i = 0; i < 10; i++)
        {
            SpawnZombie();
        }
    }

    public void SpawnZombie()
    {
        // Instantiate a new zombie Game Object at a random position
        GameObject zombie = Instantiate(zombiePrefab, new Vector3(Random.Range(0f, 10f), 0, Random.Range(0f, 10f)), Quaternion.identity);
        Animator animator = zombie.GetComponent<Animator>();

        // Randomly determine the type of zombie and assign its Animator with its corresponding Animator Controller.
        var randomValue = Random.Range(0f, 1f);
        if (randomValue <= 0.3f)
        {
            animator.runtimeAnimatorController = bigZombieAnimator;
            zombie.transform.localScale = new Vector3(1.5f, 1.5f, 1.5f);
        }
        else if (randomValue <= 0.6f)
        {
            animator.runtimeAnimatorController = smallZombieAnimator;
            zombie.transform.localScale = new Vector3(0.75f, 0.75f, 0.75f);
        }
        else
        {
            animator.runtimeAnimatorController = standardZombieAnimator;
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [animationClips](RuntimeAnimatorController-animationClips.md) | Retrieves all AnimationClip used by the controller. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
