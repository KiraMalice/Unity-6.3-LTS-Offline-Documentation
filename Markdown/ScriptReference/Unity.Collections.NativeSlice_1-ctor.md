---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeSlice_1-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeSlice_1-ctor.html"
source_sha256: 57596f8dfb6f05a8e2d18631d710380957e1dfd6d69e1c6e6f2c2705c429e592
---

# NativeSlice<T0> Constructor

### Description

Constructs a new NativeSlice from a NativeArray or NativeSlice.

---

## Declaration

```csharp
public NativeSlice<T0>(NativeArray<T> array);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The [NativeArray<T0>](Unity.Collections.NativeArray_1.md) to use. |

### Description

Constructs a new NativeSlice from a NativeArray.

Constructs a new `NativeSlice` that provides a view over the memory of the specified `NativeArray`.

---

## Declaration

```csharp
public NativeSlice<T0>(NativeArray<T> array,
int start);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The [NativeArray<T0>](Unity.Collections.NativeArray_1.md) to use. |
| start | The index of the first element from the source to include in the slice. |

### Description

Constructs a new NativeSlice from a NativeArray, with a defined start index.

Constructs a new `NativeSlice` that provides a view over the memory of the specified `NativeArray`, beginning at a specified starting index.

---

## Declaration

```csharp
public NativeSlice<T0>(NativeArray<T> array,
int start,
int length);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The [NativeArray<T0>](Unity.Collections.NativeArray_1.md) to use. |
| start | The index of the first element from the source to include in the slice. |
| length | The number of elements that the new NativeSlice will have. |

### Description

Constructs a new NativeSlice of defined length `length`, from a NativeArray with a defined start index.

Constructs a new `NativeSlice` that provides a view over a sub-region of the specified `NativeArray`, beginning at a specified starting index and covering a specific number of elements.

---

## Declaration

```csharp
public NativeSlice<T0>(NativeSlice<T> slice,
int start);
```

### Parameters

| Parameter | Description |
| --- | --- |
| slice | The [NativeSlice<T0>](Unity.Collections.NativeSlice_1.md) to use. |
| start | The index of the first element from the source slice to include in the new slice. |

### Description

Constructs a new NativeSlice from another NativeSlice, with a defined start index.

Constructs a new `NativeSlice` that provides a view over the memory of another existing `NativeSlice`, beginning at a specified starting index.

---

## Declaration

```csharp
public NativeSlice<T0>(NativeSlice<T> slice,
int start,
int length);
```

### Parameters

| Parameter | Description |
| --- | --- |
| slice | The [NativeSlice<T0>](Unity.Collections.NativeSlice_1.md) to use. |
| start | The index of the first element from the source slice to include in the new slice. |
| length | The number of elements that the new NativeSlice will have. |

### Description

Constructs a new NativeSlice of defined length `length`, from another NativeSlice, with a defined start index.

Constructs a new `NativeSlice` that provides a view over a defined sub-region of another existing `NativeSlice`, beginning at a specified starting index and covering an exact number of elements.
