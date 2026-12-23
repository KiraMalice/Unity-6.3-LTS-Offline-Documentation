---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNIHelper.GetSignature.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNIHelper.GetSignature.html"
source_sha256: 7a4ad5b501b79fec59f310d30ced66732998bb489c251c58ce65e9217d89ad55
---

# [AndroidJNIHelper](AndroidJNIHelper.md).GetSignature

## Declaration

```csharp
public static string GetSignature(object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | Object for which a signature is to be produced. |

### Description

Creates the JNI signature string for particular object type.

---

## Declaration

```csharp
public static string GetSignature(object[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | Array of object for which a signature is to be produced. |

### Description

Creates the JNI signature string for an object parameter list.

---

## Declaration

```csharp
public static string GetSignature(object[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | Array of object for which a signature is to be produced. |

### Description

Creates the JNI signature string for an object parameter list.

The generic parameter represents the method return type.
