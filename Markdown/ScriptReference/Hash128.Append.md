---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Hash128.Append.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Hash128.Append.html"
source_sha256: a6f274524c99d8895b9f6bbcb176932c9f485aacb5c4ad4cf7ce9456e794d3e5
---

# [Hash128](Hash128.md).Append

## Declaration

```csharp
public void Append(int val);
```

## Declaration

```csharp
public void Append(float val);
```

## Declaration

```csharp
public void Append(ref T val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| val | Input value. |

### Description

Hash new input data and combine with the current hash value.

The value must be an "unmanaged" C# type. Primitive types like int, float, bool, enums, pointers, or structs containing primitive types are all unmanaged types. See
[Unmanaged types](https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/unmanaged-types)
in C# language reference.  
  
The int and float overloads use a dedicated code path that is optimized for 4-byte data sizes.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var hash = new Hash128();
        hash.Append(42);
        hash.Append(13.0f);
        hash.Append("Hello");
        hash.Append(new int[] {1, 2, 3, 4, 5});
        // prints "2d6e582c3fcfb4b8f3c16650a75dc37b"
        Debug.Log(hash.ToString());
    }
}
```

---

## Declaration

```csharp
public void Append(string data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | Input data string. Note that Unity interprets the string as UTF-8 data, even if internally in C# strings are UTF-16. |

### Description

Hash new input string and combine with the current hash value.

---

## Declaration

```csharp
public void Append(T[] data);
```

## Declaration

```csharp
public void Append(List<T> data);
```

## Declaration

```csharp
public void Append(NativeArray<T> data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | Input data array. |

### Description

Hash new input data array and combine with the current hash value.

---

## Declaration

```csharp
public void Append(T[] data,
int start,
int count);
```

## Declaration

```csharp
public void Append(List<T> data,
int start,
int count);
```

## Declaration

```csharp
public void Append(NativeArray<T> data,
int start,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | Input data array. |
| start | The first element in the data to start hashing from. |
| count | Number of array elements to hash. |

### Description

Hash a slice of new input data array and combine with the current hash value.

---

## Declaration

```csharp
public void Append(void* data,
ulong size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | Raw data pointer, usually used with C# `stackalloc` data. |
| size | Data size in bytes. |

### Description

Hash new input data and combine with the current hash value.
