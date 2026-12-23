---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaObject-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaObject-ctor.html"
source_sha256: 5d080bafef2869e986b6614fc97cf269dff97b646eedd2fcfd89b5855b254041
---

# AndroidJavaObject Constructor

## Declaration

```csharp
public AndroidJavaObject(string className,
params object[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| className | Specifies the Java class name (e.g. "`java.lang.String`" or "`java/lang/String`"). |
| args | An array of parameters passed to the constructor. |

### Description

Construct an AndroidJavaObject based on the name of the class.

This essentially means locate the class type, allocate an object and run the specified constructor.

---

## Declaration

```csharp
public AndroidJavaObject(IntPtr jobject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| jobject | A reference to existing Java object. |

### Description

Create AndroidJavaObject for existing Java object.

Does not take ownership of passed reference, you still have to delete it.

---

## Declaration

```csharp
public AndroidJavaObject(IntPtr clazz,
IntPtr constructorID,
params object[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clazz | A pointer to Java class. |
| constructorID | A method ID for the constructor to be used. |
| args | An array of parameters passed to the constructor. |

### Description

Create AndroidJavaObject (and it's Java counterpart) using given Java class and constructor.
