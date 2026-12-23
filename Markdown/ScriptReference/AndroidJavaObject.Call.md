---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaObject.Call.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaObject.Call.html"
source_sha256: c1f3df619b52c08d1e8c782df99f5a235f925b924ac3d8b347525a1b522bd8bc
---

# [AndroidJavaObject](AndroidJavaObject.md).Call

## Declaration

```csharp
public void Call(string methodName,
params object[] args);
```

## Declaration

```csharp
public void Call(string methodName,
T[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | Specifies which method to call. |
| args | An array of parameters passed to the method. |

### Description

Calls a Java method on an object (non-static).

To call a method with return type 'void', use the regular version.

---

## Declaration

```csharp
public ReturnType Call(string methodName,
params object[] args);
```

## Declaration

```csharp
public ReturnType Call(string methodName,
T[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | Specifies which method to call. |
| args | An array of parameters passed to the method. |

### Description

Call a Java method on an object.

To call a Java method with a non-void return type, use the generic version.

---

## Declaration

```csharp
public void Call(IntPtr methodID,
params object[] args);
```

## Declaration

```csharp
public void Call(IntPtr methodID,
T[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | An array of parameters passed to the method. |
| methodID | The ID of the method to call. |

### Description

Calls a Java method on an object (non-static).

To call a method with return type 'void', use the regular version.

---

## Declaration

```csharp
public ReturnType Call(IntPtr methodID,
params object[] args);
```

## Declaration

```csharp
public ReturnType Call(IntPtr methodID,
T[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | An array of parameters passed to the method. |
| methodID | The ID of the method to call. |

### Description

Calls a Java method on an object (non-static).

To call a Java method with a non-void return type, use the generic version.
