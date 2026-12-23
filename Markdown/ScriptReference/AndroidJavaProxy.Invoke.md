---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaProxy.Invoke.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaProxy.Invoke.html"
source_sha256: f8902845818863988281eb868f27a5c16f65e6873eaed97c1e0dd2e1045328d7
---

# [AndroidJavaProxy](AndroidJavaProxy.md).Invoke

## Declaration

```csharp
public AndroidJavaObject Invoke(string methodName,
object[] args);
```

## Declaration

```csharp
public AndroidJavaObject Invoke(string methodName,
AndroidJavaObject[] javaArgs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | Name of the invoked java method. |
| args | Arguments passed from the java vm - converted into AndroidJavaObject, AndroidJavaClass or a primitive. |
| javaArgs | Arguments passed from the java vm - all objects are represented by AndroidJavaObject, int for instance is represented by a java.lang.Integer object. |

### Description

Called by the java vm whenever a method is invoked on the java proxy interface. You can override this to run special code on method invocation, or you can leave the implementation as is, and leave the default behavior which is to look for c# methods matching the signature of the java method.

---

## Declaration

```csharp
public IntPtr Invoke(string methodName,
IntPtr javaArgs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| methodName | Name of the invoked java method. |
| javaArgs | A reference to Java object array with arguments passed to this method. |

### Returns

**IntPtr**
A local reference to Java object, representing the return value.

### Description

Called by the java vm whenever a method is invoked on the java proxy interface. You can override this to run special code on method invocation, or you can leave the implementation as is, which will convert argument array to AndroidJavaObject[] and call other Invoke.
