---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.ObjectPool_1.Release.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.ObjectPool_1.Release.html"
source_sha256: 28fe99bc01377f6d082102395fa01fbf4c614d97a98db4e9aae960e7ecb0da8c
---

# [ObjectPool<T0>](Pool.ObjectPool_1.md).Release

## Declaration

```csharp
public void Release(T element);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | The instance to return to the pool. |

### Description

Returns the instance back to the pool. If the pool has reached maximum size, the returned instance is destroyed.

Calls to `Release` invoke the delegate passed to the constructor as the `actionOnRelease` parameter.
Any instance returned to a pool that's already full is destroyed and the `actionOnDestroy` delegate is invoked if one was provided to the constructor. The pool is considered full when the number of objects it contains is equal to the pool's maximum size, as defined by the value of the `maxSize` parameter passed to the constructor.  
  
 If collection checks are enabled, then calling `Release` on an instance that is already in the pool throws an exception. Collection checks are enabled by passing `true` as the value of the `collectionCheck` argument to the constructor. Collection checks only run in the Editor and not in a Player build.  
  
 Additional resources: [ctor](Pool.ObjectPool_1-ctor.md).
