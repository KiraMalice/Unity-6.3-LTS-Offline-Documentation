---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArray_1-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArray_1-ctor.html"
source_sha256: 56afc6105217f38fe8a5f3b18bdd8574d0830a0f5ef147b50f08251dddc55c11
---

# NativeArray<T0> Constructor

## Declaration

```csharp
public NativeArray<T0>(T[] array,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | An array to copy the data from. |
| allocator | The [Allocator](Unity.Collections.Allocator.md) to use for the data. |

### Description

Creates a NativeArray from an array of elements.

---

## Declaration

```csharp
public NativeArray<T0>(T[] array,
Unity.Collections.MemoryLabel label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | An array to copy the data from. |
| label | The [MemoryLabel](Unity.Collections.MemoryLabel.md) to allocate under. |

### Description

Creates a NativeArray from an array of elements, using the specified memory label.

---

## Declaration

```csharp
public NativeArray<T0>(NativeArray<T> array,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The [NativeArray<T0>](Unity.Collections.NativeArray_1.md) to copy the data from. |
| allocator | The [Allocator](Unity.Collections.Allocator.md) to use for the data. |

### Description

Creates a NativeArray from an existing NativeArray.

---

## Declaration

```csharp
public NativeArray<T0>(NativeArray<T> array,
Unity.Collections.MemoryLabel label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The [NativeArray<T0>](Unity.Collections.NativeArray_1.md) to copy the data from. |
| label | The [MemoryLabel](Unity.Collections.MemoryLabel.md) to allocate under. |

### Description

Creates a NativeArray from an existing NativeArray, using the specified memory label.

---

## Declaration

```csharp
public NativeArray<T0>(int length,
Unity.Collections.Allocator allocator,
Unity.Collections.NativeArrayOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| length | Number of elements to allocate. |
| allocator | The [Allocator](Unity.Collections.Allocator.md) to use for the data. |
| options | The [NativeArrayOptions](Unity.Collections.NativeArrayOptions.md) to use for the data. |

### Description

Creates a new NativeArray and allocates enough memory to fit the provided amount of elements.

---

## Declaration

```csharp
public NativeArray<T0>(int length,
Unity.Collections.MemoryLabel label,
Unity.Collections.NativeArrayOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| length | Number of elements to allocate. |
| label | The [MemoryLabel](Unity.Collections.MemoryLabel.md) to allocate under. |
| options | The [NativeArrayOptions](Unity.Collections.NativeArrayOptions.md) to use for the data. |

### Description

Creates a new NativeArray and allocates enough memory to fit the provided number of elements, using the specified memory label.
