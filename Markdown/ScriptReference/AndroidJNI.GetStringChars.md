---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetStringChars.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetStringChars.html"
source_sha256: 5f712e4304284ca8c4ad6037372eec692b015b02e337c4cf1340f0e523c77193
---

# [AndroidJNI](AndroidJNI.md).GetStringChars

## Declaration

```csharp
public static string GetStringChars(IntPtr str);
```

### Description

Returns a pointer to the array of Unicode characters of the string. This pointer is valid until ReleaseStringchars() is called.

This method is a modification of the original `GetStringChars`, which returns a pointer to an array of bytes.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
