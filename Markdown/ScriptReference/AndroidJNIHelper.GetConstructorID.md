---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNIHelper.GetConstructorID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNIHelper.GetConstructorID.html"
source_sha256: 026915498010696a46284eec6e6144be7b616b496c8b1985b124cd89b6caaefa
---

# [AndroidJNIHelper](AndroidJNIHelper.md).GetConstructorID

## Declaration

```csharp
public static IntPtr GetConstructorID(IntPtr javaClass);
```

## Declaration

```csharp
public static IntPtr GetConstructorID(IntPtr javaClass,
string signature);
```

### Parameters

| Parameter | Description |
| --- | --- |
| javaClass | Raw JNI Java class object (obtained by calling AndroidJNI.FindClass). |
| signature | Constructor method signature (e.g. obtained by calling AndroidJNIHelper.GetSignature). |

### Description

Scans a particular Java class for a constructor method matching a signature.

The signature comparison is done to allow for sub-/base-classes of the class types.
If no signature is provided the first constuctor found will be returned.  
  
Additional resources: [AndroidJNIHelper.GetSignature](AndroidJNIHelper.GetSignature.md), [AndroidJNIHelper.GetMethodID](AndroidJNIHelper.GetMethodID.md), [AndroidJNIHelper.GetFieldID](AndroidJNIHelper.GetFieldID.md).

---

## Declaration

```csharp
public static IntPtr GetConstructorID(IntPtr jclass,
object[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| javaClass | Raw JNI Java class object (obtained by calling AndroidJNI.FindClass). |
| args | Array with parameters to be passed to the constructor when invoked. |

### Description

Get a JNI method ID for a constructor based on calling arguments.

Scans a particular Java class for a constructor method matching a signature based on passed arguments.
The signature comparison is done to allow for sub-/base-classes of the class types.
