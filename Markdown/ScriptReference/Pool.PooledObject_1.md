---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.PooledObject_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.PooledObject_1.html"
source_sha256: 9672f2802b2bca4d753043f3c60407fa5885db745b100175df0fa67e229db41a
---

# PooledObject<T0>

struct in
UnityEngine.Pool

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A pooled object wraps a reference to an instance returned to the pool when the pooled object is disposed of.

It automates the return of references to avoid manual handling.

The following example shows how to use a PooledObject:

```csharp
using UnityEngine;
using UnityEngine.Pool;

public class SpawnAndConfigureOnce : MonoBehaviour
{
    [SerializeField] private GameObject visualPrefab;

    private ObjectPool<GameObject> _pool;

    void Awake()
    {
        _pool = new ObjectPool<GameObject>(
            createFunc: () => Instantiate(visualPrefab),
            actionOnGet: gameObject => gameObject.SetActive(true),
            actionOnRelease: gameObject => gameObject.SetActive(false),
            actionOnDestroy: gameObject => Destroy(gameObject),
            collectionCheck: true,   // An Editor-only check that determines if an instance is returned back to the pool. Throws an exception if the instance is already in the pool.
            defaultCapacity: 10,
            maxSize: 100);
    }

    // Demonstrates synchronous usage: all work finishes before scope ends.
    public void ShowVisualOnce(Vector3 position, Quaternion rotation)
    {
        using (PooledObject<GameObject> pooled = _pool.Get(out GameObject gameObject))
        {
            gameObject.transform.SetPositionAndRotation(position, rotation);

            // Do synchronous work only. Once we leave this scope,
            // the object is automatically returned to the pool.
            // e.g., sampling data, taking a screenshot, etc.
        } // Dispose called here -> gameObject returned to pool
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [PooledObject\_1](Pool.PooledObject_1-ctor.md) | Initializes the pooled object with a managed object and specifies the pool to which the instance is returned. |
