---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.UnregisterNatives.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.UnregisterNatives.html"
source_sha256: 5d7b3a8874dcb1af0c0b79403ab9ababcbd17b61086e48ef29ef9114820a92d6
---

# [AndroidJNI](AndroidJNI.md).UnregisterNatives

## Declaration

```csharp
public static int UnregisterNatives(IntPtr clazz);
```

### Returns

**int**
Zero on success, negative value on error. Falsely succeeds in Editor.

### Description

Unregisters native methods of a class. The class goes back to the state before it was linked or registered with its native method functions.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
