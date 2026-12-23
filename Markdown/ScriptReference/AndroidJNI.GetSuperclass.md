---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetSuperclass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetSuperclass.html"
source_sha256: 062af3214696fe02020b12e6866f1fd6d0c6b138d94daf0088f3f96894361b5d
---

# [AndroidJNI](AndroidJNI.md).GetSuperclass

## Declaration

```csharp
public static IntPtr GetSuperclass(IntPtr clazz);
```

### Description

If `clazz` represents any class other than the class `Object`, then this function returns the object that represents the superclass of the class specified by `clazz`.

If `clazz` specifies the class `Object`, or `clazz` represents an interface, this function returns `NULL`.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
