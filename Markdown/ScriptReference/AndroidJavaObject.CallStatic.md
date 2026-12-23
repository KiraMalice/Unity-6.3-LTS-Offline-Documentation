---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaObject.CallStatic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaObject.CallStatic.html"
source_sha256: 47f49e489f396a38c93e46ac24b06414997c4d8956937281a271b5c3c0c2a2c1
---

# [AndroidJavaObject](AndroidJavaObject.md).CallStatic

## Declaration

```csharp
public void CallStatic(string methodName,
params object[] args);
```

## Declaration

```csharp
public void CallStatic(string methodName,
T[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | Specifies which method to call. |
| args | An array of parameters passed to the method. |

### Description

Call a static Java method on a class.

To call a static method with return type 'void', use the regular version.

---

## Declaration

```csharp
public ReturnType CallStatic(string methodName,
params object[] args);
```

## Declaration

```csharp
public ReturnType CallStatic(string methodName,
T[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | Specifies which method to call. |
| args | An array of parameters passed to the method. |

### Description

Call a static Java method on a class.

To call a static method with a non-void return type, use the generic version.

---

## Declaration

```csharp
public void CallStatic(IntPtr methodID,
params object[] args);
```

## Declaration

```csharp
public void CallStatic(IntPtr methodID,
T[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | An array of parameters passed to the method. |
| methodID | The ID of the method to call. |

### Description

Call a static Java method on a class.

To call a static method with return type 'void', use the regular version.

---

## Declaration

```csharp
public ReturnType CallStatic(IntPtr methodID,
params object[] args);
```

## Declaration

```csharp
public ReturnType CallStatic(IntPtr methodID,
T[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | An array of parameters passed to the method. |
| methodID | The ID of the method to call. |

### Description

Call a static Java method on a class.

To call a static method with a non-void return type, use the generic version.
