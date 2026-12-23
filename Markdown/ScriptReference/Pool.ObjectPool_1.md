---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.ObjectPool_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.ObjectPool_1.html"
source_sha256: 8dc8358e9d0aa46898cb3a2d77675114dc78a77e335094dc12b7332bb902a7e0
---

# ObjectPool<T0>

class in
UnityEngine.Pool

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

  

Implements interfaces:[IObjectPool<T0>](Pool.IObjectPool_1.md)

## Declaration

```csharp

```

### Description

A stack-based pool of object instances of type T, which implements the IObjectPool interface.

Use this class to create a pool of object instances that can be reused to reduce the overhead of instantiating and destroying objects frequently.  
  
 The constructor takes delegates as arguments to allow you to define the behavior of the pool when an item is created, taken from the pool, returned to the pool, or destroyed. You can also specify the default capacity of the pool, the maximum size the pool can grow to, and whether to perform collection checks when returning an item to the pool to catch double-release errors.  
  
 Use [ObjectPool<T0>.Get](Pool.ObjectPool_1.Get.md) to get an instance from the pool. If the pool is empty then a new instance is created using the method passed as the `createFunc` parameter to the constructor. Use [ObjectPool<T0>.Release](Pool.ObjectPool_1.Release.md) to return an instance back to the pool. If the pool has reached its maximum size then the instance is destroyed using the method passed as the `actionOnDestroy` parameter to the constructor.  
  
 **Important**: `ObjectPool<T>` stores its pooled object instances in a stack-like collection, so don't assume physical contiguity of the objects in memory. `ObjectPool<T>` is not safe to call from background threads.  
  
 For more information on the concept and application of object pooling, refer to [Pooling and reusing objects](../Manual/performance-reusable-code.md) in the manual.  
  
Additional resources: [IObjectPool<T0>](Pool.IObjectPool_1.md)

```csharp
using UnityEngine;
using UnityEngine.Pool;

public class SimplePoolExample : MonoBehaviour
{
    // The pool holds plain GameObjects (you can swap this for any component type).
    private ObjectPool<GameObject> pool;

    void Awake()
    {
        // Create a pool with the four core callbacks.
        pool = new ObjectPool<GameObject>(
            createFunc: CreateItem,
            actionOnGet: OnGet,
            actionOnRelease: OnRelease,
            actionOnDestroy: OnDestroyItem,
            collectionCheck: true,   // helps catch double-release mistakes
            defaultCapacity: 10,
            maxSize: 50
        );
    }

    void Update()
    {
        // Press Space to spawn one pooled object for 1 second.
        if (Input.GetKeyDown(KeyCode.Space))
        {
            GameObject pooledObject = pool.Get();
            pooledObject.transform.position = Random.insideUnitSphere * 5f;

            // Return it to the pool after a short delay.
            StartCoroutine(ReturnAfter(pooledObject, 1f));
        }
    }

    // Creates a new pooled GameObject the first time (and whenever the pool needs more).
    private GameObject CreateItem()
    {
        GameObject pooledObject = GameObject.CreatePrimitive(PrimitiveType.Cube);
        pooledObject.name = "PooledCube";
        pooledObject.SetActive(false);
        return pooledObject;
    }

    // Called when an item is taken from the pool.
    private void OnGet(GameObject pooledObject)
    {
        pooledObject.SetActive(true);
    }

    // Called when an item is returned to the pool.
    private void OnRelease(GameObject pooledObject)
    {
        pooledObject.SetActive(false);
    }

    // Called when the pool decides to destroy an item (e.g., above max size).
    private void OnDestroyItem(GameObject pooledObject)
    {
        Destroy(pooledObject);
    }

    private System.Collections.IEnumerator ReturnAfter(GameObject pooledObject, float seconds)
    {
        yield return new WaitForSeconds(seconds);
        // Give it back to the pool.
        pool.Release(pooledObject);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [CountActive](Pool.ObjectPool_1.CountActive.md) | Number of objects that have been created by the pool but are currently in use and have not yet been returned. |
| [CountAll](Pool.ObjectPool_1.CountAll.md) | The total number of active and inactive objects. |
| [CountInactive](Pool.ObjectPool_1.CountInactive.md) | Number of objects that are currently available in the pool. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ObjectPool\_1](Pool.ObjectPool_1-ctor.md) | Creates a new ObjectPool instance. |

### Public Methods

| Method | Description |
| --- | --- |
| [Clear](Pool.ObjectPool_1.Clear.md) | Removes all pooled items and invokes the pool's action on destroy callback for each item in the pool. |
| [Dispose](Pool.ObjectPool_1.Dispose.md) | Removes all pooled items and invokes the pool's action on destroy callback for each item in the pool. |
| [Get](Pool.ObjectPool_1.Get.md) | Get an instance from the pool. If the pool is empty then a new instance is created. |
| [Release](Pool.ObjectPool_1.Release.md) | Returns the instance back to the pool. If the pool has reached maximum size, the returned instance is destroyed. |
