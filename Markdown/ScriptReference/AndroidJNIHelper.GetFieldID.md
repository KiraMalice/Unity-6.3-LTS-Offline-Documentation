---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNIHelper.GetFieldID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNIHelper.GetFieldID.html"
source_sha256: 575774501e8acd4bb57d90d0b34fb5d9096d080c3ab0c4ec90b5f1c74c39cd5c
---

# [AndroidJNIHelper](AndroidJNIHelper.md).GetFieldID

## Declaration

```csharp
public static IntPtr GetFieldID(IntPtr javaClass,
string fieldName);
```

## Declaration

```csharp
public static IntPtr GetFieldID(IntPtr javaClass,
string fieldName,
string signature);
```

## Declaration

```csharp
public static IntPtr GetFieldID(IntPtr javaClass,
string fieldName,
string signature,
bool isStatic = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| javaClass | Raw JNI Java class object (obtained by calling AndroidJNI.FindClass). |
| fieldName | Name of the field as declared in Java. |
| signature | Field signature (e.g. obtained by calling AndroidJNIHelper.GetSignature). |
| isStatic | Set to `true` for static fields; `false` for instance (nonstatic) fields. |

### Description

Scans a particular Java class for a field matching a name and a signature.

The signature comparison is done to allow sub-/base-classes of a class types.
If no signature is provided the first field with the correct name will be returned.  
  
Additional resources: [AndroidJNIHelper.GetSignature](AndroidJNIHelper.GetSignature.md), [AndroidJNIHelper.GetConstructorID](AndroidJNIHelper.GetConstructorID.md), [AndroidJNIHelper.GetMethodID](AndroidJNIHelper.GetMethodID.md).

---

## Declaration

```csharp
public static IntPtr GetFieldID(IntPtr jclass,
string fieldName,
bool isStatic);
```

### Parameters

| Parameter | Description |
| --- | --- |
| javaClass | Raw JNI Java class object (obtained by calling AndroidJNI.FindClass). |
| fieldName | Name of the field as declared in Java. |
| isStatic | Set to `true` for static fields; `false` for instance (nonstatic) fields. |

### Description

Get a JNI field ID based on type detection. Generic parameter represents the field type.

Scans a particular Java class for a field matching a signature of the field type.
The signature comparison is done to allow for sub-/base-classes of the class types.
