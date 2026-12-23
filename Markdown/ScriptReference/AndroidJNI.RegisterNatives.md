---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.RegisterNatives.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.RegisterNatives.html"
source_sha256: 022eb113e01d6d8ab5433dd51f71d1618181bd8486b5aad30511e5e430e87bda
---

# [AndroidJNI](AndroidJNI.md).RegisterNatives

## Declaration

```csharp
public static int RegisterNatives(IntPtr clazz,
JNINativeMethod[] methods);
```

### Returns

**int**
Zero on success, negative value on error. Falsely succeeds in Editor.

### Description

Registers native methods with the class specified by the clazz argument.

See [JNINativeMethod.fnPtr](JNINativeMethod-fnPtr.md) for details.
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
