---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorOverrideController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorOverrideController.html"
source_sha256: 9ff140c0d98062191586969da85305516fc13b5d8dab9f55ad39e41463c13b5c
---

# AnimatorOverrideController

class in
UnityEngine

/

Inherits from:[RuntimeAnimatorController](RuntimeAnimatorController.md)

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Interface to control Animator Override Controller.

Animator Override Controller is used to override Animation Clips from a controller to specialize animations for a given Avatar.
Swapping [Animator.runtimeAnimatorController](Animator-runtimeAnimatorController.md) with an [AnimatorOverrideController](AnimatorOverrideController.md) based on the same [AnimatorController](Animations.AnimatorController.md) at runtime doesn't reset state machine's current state.  
  
There are three ways to use the Animator Override Controller.  
**1. Create an Animator Override Controller in the Editor.**  
**2. Change one Animation Clip per frame at runtime (Basic use case).**  
In this case the indexer operator [AnimatorOverrideController.this[string]](AnimatorOverrideController.Index_operator.md) could be used, but be careful as each call will trigger a reallocation of the animator's clip bindings.

```csharp
using UnityEngine;

public class SwapWeapon : MonoBehaviour
{
    public AnimationClip[] weaponAnimationClip;

    protected Animator animator;
    protected AnimatorOverrideController animatorOverrideController;

    protected int weaponIndex;

    public void Start()
    {
        animator = GetComponent<Animator>();
        weaponIndex = 0;

        animatorOverrideController = new AnimatorOverrideController(animator.runtimeAnimatorController);
        animator.runtimeAnimatorController = animatorOverrideController;
    }

    public void Update()
    {
        if (Input.GetButtonDown("NextWeapon"))
        {
            weaponIndex = (weaponIndex + 1) % weaponAnimationClip.Length;
            animatorOverrideController["shot"] = weaponAnimationClip[weaponIndex];
        }
    }
}
```

**3. Changing many Animation Clips per frame at runtime (Advanced use case).**
  
The [AnimatorOverrideController.ApplyOverrides](AnimatorOverrideController.ApplyOverrides.md) method is well suited for this case as it reduce the number of animator's clips bindings reallocation to only one per call.

```csharp
using UnityEngine;
using System.Collections.Generic;

public class AnimationClipOverrides : List<KeyValuePair<AnimationClip, AnimationClip>>
{
    public AnimationClipOverrides(int capacity) : base(capacity) {}

    public AnimationClip this[string name]
    {
        get { return this.Find(x => x.Key.name.Equals(name)).Value; }
        set
        {
            int index = this.FindIndex(x => x.Key.name.Equals(name));
            if (index != -1)
                this[index] = new KeyValuePair<AnimationClip, AnimationClip>(this[index].Key, value);
        }
    }
}

public class Weapon
{
    public AnimationClip singleAttack;
    public AnimationClip comboAttack;
    public AnimationClip dashAttack;
    public AnimationClip smashAttack;
}

public class SwapWeapon : MonoBehaviour
{
    public Weapon[] weapons;

    protected Animator animator;
    protected AnimatorOverrideController animatorOverrideController;

    protected int weaponIndex;

    protected AnimationClipOverrides clipOverrides;
    public void Start()
    {
        animator = GetComponent<Animator>();
        weaponIndex = 0;

        animatorOverrideController = new AnimatorOverrideController(animator.runtimeAnimatorController);
        animator.runtimeAnimatorController = animatorOverrideController;

        clipOverrides = new AnimationClipOverrides(animatorOverrideController.overridesCount);
        animatorOverrideController.GetOverrides(clipOverrides);
    }

    public void Update()
    {
        if (Input.GetButtonDown("NextWeapon"))
        {
            weaponIndex = (weaponIndex + 1) % weapons.Length;
            clipOverrides["SingleAttack"] = weapons[weaponIndex].singleAttack;
            clipOverrides["ComboAttack"] = weapons[weaponIndex].comboAttack;
            clipOverrides["DashAttack"] = weapons[weaponIndex].dashAttack;
            clipOverrides["SmashAttack"] = weapons[weaponIndex].smashAttack;
            animatorOverrideController.ApplyOverrides(clipOverrides);
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [overridesCount](AnimatorOverrideController-overridesCount.md) | Returns the count of overrides. |
| [runtimeAnimatorController](AnimatorOverrideController-runtimeAnimatorController.md) | The Runtime Animator Controller that the Animator Override Controller overrides. |
| [this[string]](AnimatorOverrideController.Index_operator.md) | Returns either the overriding Animation Clip if set or the original Animation Clip named name. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AnimatorOverrideController](AnimatorOverrideController-ctor.md) | Creates an empty Animator Override Controller. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyOverrides](AnimatorOverrideController.ApplyOverrides.md) | Applies the list of overrides on this Animator Override Controller. |
| [GetOverrides](AnimatorOverrideController.GetOverrides.md) | Gets the list of Animation Clip overrides currently defined in this Animator Override Controller. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |
| [animationClips](RuntimeAnimatorController-animationClips.md) | Retrieves all AnimationClip used by the controller. |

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
