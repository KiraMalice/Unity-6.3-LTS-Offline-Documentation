---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticDoubleMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticDoubleMethod.html"
source_sha256: f45c1bdc401d40e0cb05ec2ff68caa6e1f02e85b41c38c256e2ab4ebabd5d4b4
---

# [AndroidJNI](AndroidJNI.md).CallStaticDoubleMethod

## Declaration

```csharp
public static double CallStaticDoubleMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
