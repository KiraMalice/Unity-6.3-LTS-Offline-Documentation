---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object.Instantiate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object.Instantiate.html"
source_sha256: 3851e89d877d652809329758b734ca57d8256a0939b36871c0425b44abf7d2c2
---

# [Object](Object.md).Instantiate

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
public static Object Instantiate(Object original);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | An existing object that you want to make a copy of. |

### Returns

**Object**
The instantiated clone.

### Description

Clones the object `original` and returns the clone.

This method makes a copy of an object, similar to the **Duplicate** command in the Editor.  
  
When you clone a [GameObject](GameObject.md) or [Component](Component.md), Unity also clones all of its child objects and components, and sets their properties to match the original. If you clone a [Component](Component.md), Unity also clones the [GameObject](GameObject.md) that the component is attached to.  
  
This overload doesn't set a position, rotation, or parent for the clone. By default, the new object has no parent, even if `original` has one. To set a position, rotation, or parent, use one of the other overloads, or an overload that takes an [InstantiateParameters](InstantiateParameters.md) struct to pass any combination of these values.  
  
The clone keeps the active state of the original, so if `original` is inactive, the clone is also inactive. For the clone and each object in its hierarchy, Unity calls the `Awake` and `OnEnable` methods on a [MonoBehaviour](MonoBehaviour.md) or [Component](Component.md) only if it's active in the hierarchy when you call this method.  
  
**Note:** When this method clones a child object, it also clones that child's own children. To prevent a stack overflow, Unity limits this nested cloning. If the cloning exceeds more than half of the stack size, Unity throws an `InsufficientExecutionStackException`.  
  
This method doesn't create a prefab connection to the new object. To create an object with a prefab connection, use [PrefabUtility.InstantiatePrefab](PrefabUtility.InstantiatePrefab.md) instead.  
  
Additional resources:  
  
[Instantiating prefabs at run time](../Manual/instantiating-prefabs.md)  
[PrefabUtility.InstantiatePrefab](PrefabUtility.InstantiatePrefab.md).

---

## Declaration

```csharp
public static Object Instantiate(Object original,
SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | An existing object that you want to make a copy of. |
| scene | The scene to add the new object to. |

### Returns

**Object**
The instantiated clone.

### Description

Clones the object `original` and adds the clone to the specified scene.

This overload adds the clone to a specific loaded scene instead of the active scene.

---

## Declaration

```csharp
public static Object Instantiate(Object original,
Transform parent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | An existing object that you want to make a copy of. |
| parent | The [Transform](Transform.md) to set as the parent of the new object. |

### Returns

**Object**
The instantiated clone.

### Description

Clones the object `original` and sets `parent` as the parent of the clone.

This overload sets a parent for the clone but doesn't set a position or rotation. Unity uses the existing object's position and rotation as the clone's local position and rotation, relative to `parent`.  
  
To keep the existing object's world position and rotation instead, use Object.Instantiate(Object,Transform,bool) and set `instantiateInWorldSpace` to true.

---

## Declaration

```csharp
public static Object Instantiate(Object original,
Transform parent,
bool instantiateInWorldSpace);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | An existing object that you want to make a copy of. |
| parent | The [Transform](Transform.md) to set as the parent of the new object. |
| instantiateInWorldSpace | Set to true to keep the new object's world position and rotation. Set to false to position the new object relative to `parent`. |

### Returns

**Object**
The instantiated clone.

### Description

Clones the object `original`, sets `parent` as the parent of the clone, and sets whether the clone keeps its local or world position.

If `instantiateInWorldSpace` is false, Unity uses the existing object's position and rotation as the clone's local position and rotation, relative to `parent`. If `instantiateInWorldSpace` is true, Unity keeps the existing object's world position and rotation.  
  
The following example instantiates a prefab as a child of another [GameObject](GameObject.md), first keeping the prefab's local position relative to the parent, then keeping its original world position.

```csharp
using UnityEngine;

// Instantiate a Prefab as a child of another object.

public class Example : MonoBehaviour
{
    // Assign a Prefab in the Inspector.
    public GameObject prefab;

    // Assign the Transform to use as the parent in the Inspector.
    public Transform parent;

    void Start()
    {
        // Instantiate the Prefab as a child of parent.
        // The clone keeps its local position and rotation relative to parent.
        Instantiate(prefab, parent);

        // Pass true for instantiateInWorldSpace to keep the Prefab's
        // original world position and rotation instead.
        Instantiate(prefab, parent, true);
    }
}
```

---

## Declaration

```csharp
public static Object Instantiate(Object original,
Vector3 position,
Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | An existing object that you want to make a copy of. |
| position | The position for the new object, in world space. |
| rotation | The orientation of the new object. |

### Returns

**Object**
The instantiated clone.

### Description

Clones the object `original` and sets the position and rotation of the clone.

Unity uses the `position` and `rotation` that you specify as the clone's position and rotation in world space. The new object has no parent.  
  
You can use this method to create new objects at runtime, such as projectiles or particle systems for explosion effects.

```csharp
using UnityEngine;

// Instantiate a rigidbody then set the velocity

public class Example : MonoBehaviour
{
    // Assign a Rigidbody component in the inspector to instantiate

    public Rigidbody projectile;

    void Update()
    {
        // Ctrl was pressed, launch a projectile
        if (Input.GetButtonDown("Fire1"))
        {
            // Instantiate the projectile at the position and rotation of this transform
            Rigidbody clone;
            clone = Instantiate(projectile, transform.position, transform.rotation);

            // Give the cloned object an initial velocity along the current
            // object's Z axis
            clone.velocity = transform.TransformDirection(Vector3.forward * 10);
        }
    }
}
```

You can also use this method to clone script instances directly. Unity clones the entire [GameObject](GameObject.md) hierarchy and returns the cloned script instance.

```csharp
using UnityEngine;
using System.Collections;

public class Missile : MonoBehaviour
{
    public int timeoutDestructor;

    // ...other code...
}


public class ExampleClass : MonoBehaviour
{
    // Instantiate a Prefab with an attached Missile script
    public Missile projectile;

    void Update()
    {
        // Ctrl was pressed, launch a projectile
        if (Input.GetButtonDown("Fire1"))
        {
            // Instantiate the projectile at the position and rotation of this transform
            Missile clone = Instantiate(projectile, transform.position, transform.rotation);

            // Set the missiles timeout destructor to 5
            clone.timeoutDestructor = 5;
        }
    }
}
```

You can also instantiate multiple clones at different positions.

```csharp
// Instantiates 10 copies of Prefab each 2 units apart from each other

using UnityEngine;

public class Example : MonoBehaviour
{
    public GameObject prefab;
    void Start()
    {
        for (var i = 0; i < 10; i++)
        {
            Instantiate(prefab, new Vector3(i * 2.0f, 0, 0), Quaternion.identity);
        }
    }
}
```

---

## Declaration

```csharp
public static Object Instantiate(Object original,
Vector3 position,
Quaternion rotation,
Transform parent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | An existing object that you want to make a copy of. |
| position | The position for the new object, in world space. |
| rotation | The orientation of the new object. |
| parent | The [Transform](Transform.md) to set as the parent of the new object. |

### Returns

**Object**
The instantiated clone.

### Description

Clones the object `original`, sets the position and rotation of the clone, and sets `parent` as the parent of the clone.

Unity uses the `position` and `rotation` that you specify as the clone's position and rotation in world space, and sets `parent` as the parent of the clone.

---

## Declaration

```csharp
public static T Instantiate(T original);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | Object of type T that you want to clone. |

### Returns

**T**
The instantiated cloned object of type T.

### Description

Clones the object of type T and returns the clone.

You can use generic types to instantiate objects so you don't have to cast the result to a specific type. For more information on generics in C#, refer to Microsoft's [Generic methods]( https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/generics/generic-methods) documentation.

```csharp
using UnityEngine;

public class Missile : MonoBehaviour
{
    // ...other code...
}

public class InstantiateGenericsExample : MonoBehaviour
{
    public Missile missile;

    void Start()
    {
        Missile missileCopy = Instantiate<Missile>(missile);
    }
}
```

---

## Declaration

```csharp
public static T Instantiate(T original,
InstantiateParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | Object of type T that you want to clone. |
| parameters | An [InstantiateParameters](InstantiateParameters.md) struct that specifies options for the new object, such as its parent, the scene to add it to, and whether to use world space. |

### Returns

**T**
The instantiated cloned object of type T.

### Description

Clones the object of type T using the settings in `parameters`, and returns the clone.

---

## Declaration

```csharp
public static T Instantiate(T original,
Transform parent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | Object of type T that you want to clone. |
| parent | The [Transform](Transform.md) to set as the parent of the new object. |

### Returns

**T**
The instantiated cloned object of type T.

### Description

Clones the object of type T and sets `parent` as the parent of the clone.

---

## Declaration

```csharp
public static T Instantiate(T original,
Transform parent,
bool worldPositionStays);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | Object of type T that you want to clone. |
| parent | The [Transform](Transform.md) to set as the parent of the new object. |
| worldPositionStays | Set to true to keep the new object's world position and rotation. Set to false to position the new object relative to `parent`. |

### Returns

**T**
The instantiated cloned object of type T.

### Description

Clones the object of type T, sets `parent` as the parent of the clone, and sets whether the clone keeps its local or world position.

---

## Declaration

```csharp
public static T Instantiate(T original,
Vector3 position,
Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | Object of type T that you want to clone. |
| position | The position for the new object, in world space. |
| rotation | The orientation of the new object. |

### Returns

**T**
The instantiated cloned object of type T.

### Description

Clones the object of type T and sets the position and rotation of the clone.

---

## Declaration

```csharp
public static T Instantiate(T original,
Vector3 position,
Quaternion rotation,
InstantiateParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | Object of type T that you want to clone. |
| position | The position for the new object, in world space. |
| rotation | The orientation of the new object. |
| parameters | An [InstantiateParameters](InstantiateParameters.md) struct that specifies options for the new object, such as its parent, the scene to add it to, and whether to use world space. |

### Returns

**T**
The instantiated cloned object of type T.

### Description

Clones the object of type T, sets the position and rotation of the clone, and applies the settings in `parameters`.

---

## Declaration

```csharp
public static T Instantiate(T original,
Vector3 position,
Quaternion rotation,
Transform parent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | Object of type T that you want to clone. |
| position | The position for the new object, in world space. |
| rotation | The orientation of the new object. |
| parent | The [Transform](Transform.md) to set as the parent of the new object. |

### Returns

**T**
The instantiated cloned object of type T.

### Description

Clones the object of type T, sets the position and rotation of the clone, and sets `parent` as the parent of the clone.
