---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.NewObjectArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.NewObjectArray.html"
source_sha256: 575df19864dca2db488dbbfee319524057f35ef875b2cd2dcb5ec1f41205d8e3
---

# [AndroidJNI](AndroidJNI.md).NewObjectArray

## Declaration

```csharp
public static IntPtr NewObjectArray(int size,
IntPtr clazz,
IntPtr obj);
```

### Description

Constructs a new array holding objects in class `clazz`. All elements are initially set to `obj`.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
