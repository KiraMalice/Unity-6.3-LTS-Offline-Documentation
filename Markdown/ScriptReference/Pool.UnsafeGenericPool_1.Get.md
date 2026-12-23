---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.UnsafeGenericPool_1.Get.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.UnsafeGenericPool_1.Get.html"
source_sha256: fc2f98dd2b91f20dfab6857f60f0037a1989ab1ffb9c4ef3c84d65cc8d17f8eb
---

# [UnsafeGenericPool<T0>](Pool.UnsafeGenericPool_1.md).Get

## Declaration

```csharp
public static T Get();
```

### Returns

**T**
A pooled object or a new instance if the pool is empty.

### Description

Get an instance from the pool. If the pool is empty then a new instance will be created.

---

## Declaration

```csharp
public static PooledObject<T> Get(out T value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Out parameter that will contain a reference to an instance from the pool. |

### Returns

**PooledObject<T>**
A PooledObject that will return the instance back to the pool when its Dispose method is called.

### Description

Returns a PooledObject that will automatically return the instance to the pool when it is disposed.
