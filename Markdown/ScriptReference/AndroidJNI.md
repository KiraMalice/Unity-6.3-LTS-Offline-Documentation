---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.html"
source_sha256: ac6573321936893a9c1e5c9b5903335fff5b4a6e2342f42d55ef0017501c0b94
---

# AndroidJNI

class in
UnityEngine

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

'Raw' JNI interface to Android Java VM from Unity scripting (C#).  
  
**Note:** Using *raw* JNI functions requires advanced knowledge of the Android Java Native Interface (JNI). *Please take note.*

### Static Methods

| Method | Description |
| --- | --- |
| [AllocObject](AndroidJNI.AllocObject.md) | Allocates a new Java object without invoking any of the constructors for the object. |
| [AttachCurrentThread](AndroidJNI.AttachCurrentThread.md) | Attaches the current thread to a Java (Dalvik) VM. |
| [CallBooleanMethod](AndroidJNI.CallBooleanMethod.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallBooleanMethodUnsafe](AndroidJNI.CallBooleanMethodUnsafe.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallCharMethod](AndroidJNI.CallCharMethod.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallCharMethodUnsafe](AndroidJNI.CallCharMethodUnsafe.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallDoubleMethod](AndroidJNI.CallDoubleMethod.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallDoubleMethodUnsafe](AndroidJNI.CallDoubleMethodUnsafe.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallFloatMethod](AndroidJNI.CallFloatMethod.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallFloatMethodUnsafe](AndroidJNI.CallFloatMethodUnsafe.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallIntMethod](AndroidJNI.CallIntMethod.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallIntMethodUnsafe](AndroidJNI.CallIntMethodUnsafe.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallLongMethod](AndroidJNI.CallLongMethod.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallLongMethodUnsafe](AndroidJNI.CallLongMethodUnsafe.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallObjectMethod](AndroidJNI.CallObjectMethod.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallObjectMethodUnsafe](AndroidJNI.CallObjectMethodUnsafe.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallSByteMethod](AndroidJNI.CallSByteMethod.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallSByteMethodUnsafe](AndroidJNI.CallSByteMethodUnsafe.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallShortMethod](AndroidJNI.CallShortMethod.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallShortMethodUnsafe](AndroidJNI.CallShortMethodUnsafe.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallStaticBooleanMethod](AndroidJNI.CallStaticBooleanMethod.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticBooleanMethodUnsafe](AndroidJNI.CallStaticBooleanMethodUnsafe.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticCharMethod](AndroidJNI.CallStaticCharMethod.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticCharMethodUnsafe](AndroidJNI.CallStaticCharMethodUnsafe.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticDoubleMethod](AndroidJNI.CallStaticDoubleMethod.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticDoubleMethodUnsafe](AndroidJNI.CallStaticDoubleMethodUnsafe.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticFloatMethod](AndroidJNI.CallStaticFloatMethod.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticFloatMethodUnsafe](AndroidJNI.CallStaticFloatMethodUnsafe.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticIntMethod](AndroidJNI.CallStaticIntMethod.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticIntMethodUnsafe](AndroidJNI.CallStaticIntMethodUnsafe.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticLongMethod](AndroidJNI.CallStaticLongMethod.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticLongMethodUnsafe](AndroidJNI.CallStaticLongMethodUnsafe.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticObjectMethod](AndroidJNI.CallStaticObjectMethod.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticObjectMethodUnsafe](AndroidJNI.CallStaticObjectMethodUnsafe.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticSByteMethod](AndroidJNI.CallStaticSByteMethod.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticSByteMethodUnsafe](AndroidJNI.CallStaticSByteMethodUnsafe.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticShortMethod](AndroidJNI.CallStaticShortMethod.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticShortMethodUnsafe](AndroidJNI.CallStaticShortMethodUnsafe.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticStringMethod](AndroidJNI.CallStaticStringMethod.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticStringMethodUnsafe](AndroidJNI.CallStaticStringMethodUnsafe.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticVoidMethod](AndroidJNI.CallStaticVoidMethod.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStaticVoidMethodUnsafe](AndroidJNI.CallStaticVoidMethodUnsafe.md) | Invokes the specified methodID static method on a Java object, optionally passing in an array of arguments (args). |
| [CallStringMethod](AndroidJNI.CallStringMethod.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallStringMethodUnsafe](AndroidJNI.CallStringMethodUnsafe.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallVoidMethod](AndroidJNI.CallVoidMethod.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [CallVoidMethodUnsafe](AndroidJNI.CallVoidMethodUnsafe.md) | Calls a Java instance method defined by methodID, optionally passing an array of arguments (args) to the method. |
| [DeleteGlobalRef](AndroidJNI.DeleteGlobalRef.md) | Deletes the global reference pointed to by obj. |
| [DeleteLocalRef](AndroidJNI.DeleteLocalRef.md) | Deletes the local reference pointed to by obj. |
| [DeleteWeakGlobalRef](AndroidJNI.DeleteWeakGlobalRef.md) | Deletes the global weak reference pointed to by obj. |
| [DetachCurrentThread](AndroidJNI.DetachCurrentThread.md) | Detaches the current thread from a Java (Dalvik) VM. |
| [EnsureLocalCapacity](AndroidJNI.EnsureLocalCapacity.md) | Ensures that at least a given number of local references can be created in the current thread. |
| [ExceptionClear](AndroidJNI.ExceptionClear.md) | Clears any exception that is currently being thrown. |
| [ExceptionDescribe](AndroidJNI.ExceptionDescribe.md) | Prints an exception and a backtrace of the stack to the logcat |
| [ExceptionOccurred](AndroidJNI.ExceptionOccurred.md) | Determines if an exception is being thrown. |
| [FatalError](AndroidJNI.FatalError.md) | Raises a fatal error and does not expect the VM to recover. This function does not return. |
| [FindClass](AndroidJNI.FindClass.md) | This function loads a locally-defined class. |
| [FromBooleanArray](AndroidJNI.FromBooleanArray.md) | Converts a Java array of boolean to a managed array of System.Boolean. |
| [FromCharArray](AndroidJNI.FromCharArray.md) | Converts a Java array of char to a managed array of System.Char. |
| [FromDoubleArray](AndroidJNI.FromDoubleArray.md) | Converts a Java array of double to a managed array of System.Double. |
| [FromFloatArray](AndroidJNI.FromFloatArray.md) | Converts a Java array of float to a managed array of System.Single. |
| [FromIntArray](AndroidJNI.FromIntArray.md) | Converts a Java array of int to a managed array of System.Int32. |
| [FromLongArray](AndroidJNI.FromLongArray.md) | Converts a Java array of long to a managed array of System.Int64. |
| [FromObjectArray](AndroidJNI.FromObjectArray.md) | Converts a Java array of java.lang.Object to a managed array of System.IntPtr, representing Java objects. |
| [FromReflectedField](AndroidJNI.FromReflectedField.md) | Converts a java.lang.reflect.Field to a field ID. |
| [FromReflectedMethod](AndroidJNI.FromReflectedMethod.md) | Converts a java.lang.reflect.Method or java.lang.reflect.Constructor object to a method ID. |
| [FromSByteArray](AndroidJNI.FromSByteArray.md) | Converts a Java array of byte to a managed array of System.SByte. |
| [FromShortArray](AndroidJNI.FromShortArray.md) | Converts a Java array of short to a managed array of System.Int16. |
| [GetArrayLength](AndroidJNI.GetArrayLength.md) | Returns the number of elements in the array. |
| [GetBooleanArrayElement](AndroidJNI.GetBooleanArrayElement.md) | Returns the value of one element of a primitive array. |
| [GetBooleanField](AndroidJNI.GetBooleanField.md) | Returns the value of an instance (nonstatic) field of an object. |
| [GetCharArrayElement](AndroidJNI.GetCharArrayElement.md) | Returns the value of one element of a primitive array. |
| [GetCharField](AndroidJNI.GetCharField.md) | Returns the value of an instance (nonstatic) field of an object. |
| [GetDirectBufferAddress](AndroidJNI.GetDirectBufferAddress.md) | Fetches and returns the starting address of the memory region referenced by the given direct java.nio.Buffer. |
| [GetDirectBufferCapacity](AndroidJNI.GetDirectBufferCapacity.md) | Fetches and returns the capacity of the memory region referenced by the given direct java.nio.Buffer. |
| [GetDirectByteBuffer](AndroidJNI.GetDirectByteBuffer.md) | Returns the NativeArray backed by the same memory region as the given direct java.nio.Buffer. |
| [GetDirectSByteBuffer](AndroidJNI.GetDirectSByteBuffer.md) | Returns the NativeArray backed by the same memory region as the given direct java.nio.Buffer. |
| [GetDoubleArrayElement](AndroidJNI.GetDoubleArrayElement.md) | Returns the value of one element of a primitive array. |
| [GetDoubleField](AndroidJNI.GetDoubleField.md) | Returns the value of an instance (nonstatic) field of an object. |
| [GetFieldID](AndroidJNI.GetFieldID.md) | Returns the field ID for an instance (nonstatic) field of a class. |
| [GetFloatArrayElement](AndroidJNI.GetFloatArrayElement.md) | Returns the value of one element of a primitive array. |
| [GetFloatField](AndroidJNI.GetFloatField.md) | Returns the value of an instance (nonstatic) field of an object. |
| [GetIntArrayElement](AndroidJNI.GetIntArrayElement.md) | Returns the value of one element of a primitive array. |
| [GetIntField](AndroidJNI.GetIntField.md) | Returns the value of an instance (nonstatic) field of an object. |
| [GetJavaVM](AndroidJNI.GetJavaVM.md) | Returns the pointer to JavaVM. |
| [GetLongArrayElement](AndroidJNI.GetLongArrayElement.md) | Returns the value of one element of a primitive array. |
| [GetLongField](AndroidJNI.GetLongField.md) | Returns the value of an instance (nonstatic) field of an object. |
| [GetMethodID](AndroidJNI.GetMethodID.md) | Returns the method ID for an instance (nonstatic) method of a class or interface. |
| [GetObjectArrayElement](AndroidJNI.GetObjectArrayElement.md) | Returns an element of an Object array. |
| [GetObjectClass](AndroidJNI.GetObjectClass.md) | Returns the class of an object. |
| [GetObjectField](AndroidJNI.GetObjectField.md) | Returns the value of an instance (nonstatic) field of an object. |
| [GetSByteArrayElement](AndroidJNI.GetSByteArrayElement.md) | Returns the value of one element of a primitive array. |
| [GetSByteField](AndroidJNI.GetSByteField.md) | Returns the value of an instance (nonstatic) field of an object. |
| [GetShortArrayElement](AndroidJNI.GetShortArrayElement.md) | Returns the value of one element of a primitive array. |
| [GetShortField](AndroidJNI.GetShortField.md) | Returns the value of an instance (nonstatic) field of an object. |
| [GetStaticBooleanField](AndroidJNI.GetStaticBooleanField.md) | Returns the value of a static field of an object. |
| [GetStaticCharField](AndroidJNI.GetStaticCharField.md) | Returns the value of a static field of an object. |
| [GetStaticDoubleField](AndroidJNI.GetStaticDoubleField.md) | Returns the value of a static field of an object. |
| [GetStaticFieldID](AndroidJNI.GetStaticFieldID.md) | Returns the field ID for a static field of a class. |
| [GetStaticFloatField](AndroidJNI.GetStaticFloatField.md) | Returns the value of a static field of an object. |
| [GetStaticIntField](AndroidJNI.GetStaticIntField.md) | Returns the value of a static field of an object. |
| [GetStaticLongField](AndroidJNI.GetStaticLongField.md) | Returns the value of a static field of an object. |
| [GetStaticMethodID](AndroidJNI.GetStaticMethodID.md) | Returns the method ID for a static method of a class. |
| [GetStaticObjectField](AndroidJNI.GetStaticObjectField.md) | Returns the value of a static field of an object. |
| [GetStaticSByteField](AndroidJNI.GetStaticSByteField.md) | Returns the value of a static field of an object. |
| [GetStaticShortField](AndroidJNI.GetStaticShortField.md) | Returns the value of a static field of an object. |
| [GetStaticStringField](AndroidJNI.GetStaticStringField.md) | Returns the value of a static field of an object. |
| [GetStringChars](AndroidJNI.GetStringChars.md) | Returns a pointer to the array of Unicode characters of the string. This pointer is valid until ReleaseStringchars() is called. |
| [GetStringField](AndroidJNI.GetStringField.md) | Returns the value of an instance (nonstatic) field of an object. |
| [GetStringLength](AndroidJNI.GetStringLength.md) | Returns the length (the count of Unicode characters) of a Java string. |
| [GetStringUTFChars](AndroidJNI.GetStringUTFChars.md) | Returns a managed string object representing the string in modified UTF-8 encoding. |
| [GetStringUTFLength](AndroidJNI.GetStringUTFLength.md) | Returns the length in bytes of the modified UTF-8 representation of a string. |
| [GetSuperclass](AndroidJNI.GetSuperclass.md) | If clazz represents any class other than the class Object, then this function returns the object that represents the superclass of the class specified by clazz. |
| [GetVersion](AndroidJNI.GetVersion.md) | Returns the version of the native method interface. |
| [InvokeAttached](AndroidJNI.InvokeAttached.md) | Calls AndroidJNI.AttachCurrentThread (if necessary) before invoking a delegate, and then calls AndroidJNI.DetachCurrentThread. |
| [IsAssignableFrom](AndroidJNI.IsAssignableFrom.md) | Determines whether an object of clazz1 can be safely cast to clazz2. |
| [IsInstanceOf](AndroidJNI.IsInstanceOf.md) | Tests whether an object is an instance of a class. |
| [IsSameObject](AndroidJNI.IsSameObject.md) | Tests whether two references refer to the same Java object. |
| [NewBooleanArray](AndroidJNI.NewBooleanArray.md) | Constructs a new primitive array object. |
| [NewCharArray](AndroidJNI.NewCharArray.md) | Constructs a new primitive array object. |
| [NewDirectByteBuffer](AndroidJNI.NewDirectByteBuffer.md) | Allocates and returns a direct java.nio.ByteBuffer referring to the block of memory starting at the memory address address and extending capacity bytes. |
| [NewDoubleArray](AndroidJNI.NewDoubleArray.md) | Constructs a new primitive array object. |
| [NewFloatArray](AndroidJNI.NewFloatArray.md) | Constructs a new primitive array object. |
| [NewGlobalRef](AndroidJNI.NewGlobalRef.md) | Creates a new global reference to the object referred to by the obj argument. |
| [NewIntArray](AndroidJNI.NewIntArray.md) | Constructs a new primitive array object. |
| [NewLocalRef](AndroidJNI.NewLocalRef.md) | Creates a new local reference that refers to the same object as obj. |
| [NewLongArray](AndroidJNI.NewLongArray.md) | Constructs a new primitive array object. |
| [NewObject](AndroidJNI.NewObject.md) | Constructs a new Java object. The method ID indicates which constructor method to invoke. This ID must be obtained by calling GetMethodID() with <init> as the method name and void (V) as the return type. |
| [NewObjectA](AndroidJNI.NewObjectA.md) | Constructs a new Java object. The method ID indicates which constructor method to invoke. This ID must be obtained by calling GetMethodID() with <init> as the method name and void (V) as the return type. |
| [NewObjectArray](AndroidJNI.NewObjectArray.md) | Constructs a new array holding objects in class clazz. All elements are initially set to obj. |
| [NewSByteArray](AndroidJNI.NewSByteArray.md) | Constructs a new primitive array object. |
| [NewShortArray](AndroidJNI.NewShortArray.md) | Constructs a new primitive array object. |
| [NewString](AndroidJNI.NewString.md) | Constructs a new java.lang.String object from an array of Unicode characters. |
| [NewStringUTF](AndroidJNI.NewStringUTF.md) | Constructs a new java.lang.String object from an array of characters in modified UTF-8 encoding. |
| [NewWeakGlobalRef](AndroidJNI.NewWeakGlobalRef.md) | Creates a new global weak reference to the object referred to by the obj argument. |
| [PopLocalFrame](AndroidJNI.PopLocalFrame.md) | Pops off the current local reference frame, frees all the local references, and returns a local reference in the previous local reference frame for the given result object. |
| [PushLocalFrame](AndroidJNI.PushLocalFrame.md) | Creates a new local reference frame, in which at least a given number of local references can be created. |
| [RegisterNatives](AndroidJNI.RegisterNatives.md) | Registers native methods with the class specified by the clazz argument. |
| [SetBooleanArrayElement](AndroidJNI.SetBooleanArrayElement.md) | Sets the boolean value of one element in a primitive array. |
| [SetBooleanField](AndroidJNI.SetBooleanField.md) | Sets the value of an instance field of the specified object. |
| [SetCharArrayElement](AndroidJNI.SetCharArrayElement.md) | Sets the char value of one element in a primitive array. |
| [SetCharField](AndroidJNI.SetCharField.md) | Sets the value of an instance field of the specified object. |
| [SetDoubleArrayElement](AndroidJNI.SetDoubleArrayElement.md) | Sets the double value of one element in a primitive array. |
| [SetDoubleField](AndroidJNI.SetDoubleField.md) | Sets the value of an instance field of the specified object. |
| [SetFloatArrayElement](AndroidJNI.SetFloatArrayElement.md) | Sets the float value of one element in a primitive array. |
| [SetFloatField](AndroidJNI.SetFloatField.md) | Sets the value of an instance field of the specified object. |
| [SetIntArrayElement](AndroidJNI.SetIntArrayElement.md) | Sets the int value of one element in a primitive array. |
| [SetIntField](AndroidJNI.SetIntField.md) | Sets the value of an instance field of the specified object. |
| [SetLongArrayElement](AndroidJNI.SetLongArrayElement.md) | Sets the long value of one element in a primitive array. |
| [SetLongField](AndroidJNI.SetLongField.md) | Sets the value of an instance field of the specified object. |
| [SetObjectArrayElement](AndroidJNI.SetObjectArrayElement.md) | Sets an element of an Object array. |
| [SetObjectField](AndroidJNI.SetObjectField.md) | Sets the value of an instance field of the specified object. |
| [SetSByteArrayElement](AndroidJNI.SetSByteArrayElement.md) | Sets the sbyte value of one element in a primitive array. |
| [SetSByteField](AndroidJNI.SetSByteField.md) | Sets the value of an instance field of the specified object. |
| [SetShortArrayElement](AndroidJNI.SetShortArrayElement.md) | Sets the short value of one element in a primitive array. |
| [SetShortField](AndroidJNI.SetShortField.md) | Sets the value of an instance field of the specified object. |
| [SetStaticBooleanField](AndroidJNI.SetStaticBooleanField.md) | Sets the value of a static field in the specified object. |
| [SetStaticCharField](AndroidJNI.SetStaticCharField.md) | Sets the value of a static field in the specified object. |
| [SetStaticDoubleField](AndroidJNI.SetStaticDoubleField.md) | Sets the value of a static field in the specified object. |
| [SetStaticFloatField](AndroidJNI.SetStaticFloatField.md) | Sets the value of a static field in the specified object. |
| [SetStaticIntField](AndroidJNI.SetStaticIntField.md) | Sets the value of a static field in the specified object. |
| [SetStaticLongField](AndroidJNI.SetStaticLongField.md) | Sets the value of a static field in the specified object. |
| [SetStaticObjectField](AndroidJNI.SetStaticObjectField.md) | Sets the value of a static field in the specified object. |
| [SetStaticSByteField](AndroidJNI.SetStaticSByteField.md) | Sets the value of a static field in the specified object. |
| [SetStaticShortField](AndroidJNI.SetStaticShortField.md) | Sets the value of a static field in the specified object. |
| [SetStaticStringField](AndroidJNI.SetStaticStringField.md) | Sets the value of a static field in the specified object. |
| [SetStringField](AndroidJNI.SetStringField.md) | Sets the value of an instance field of the specified object. |
| [Throw](AndroidJNI.Throw.md) | Causes a java.lang.Throwable object to be thrown. |
| [ThrowNew](AndroidJNI.ThrowNew.md) | Constructs an exception object from the specified class with the message specified by message and causes that exception to be thrown. |
| [ToBooleanArray](AndroidJNI.ToBooleanArray.md) | Converts a managed array of System.Boolean to a Java array of boolean. |
| [ToCharArray](AndroidJNI.ToCharArray.md) | Converts a managed array of System.Char to a Java array of char. |
| [ToDoubleArray](AndroidJNI.ToDoubleArray.md) | Converts a managed array of System.Double to a Java array of double. |
| [ToFloatArray](AndroidJNI.ToFloatArray.md) | Converts a managed array of System.Single to a Java array of float. |
| [ToIntArray](AndroidJNI.ToIntArray.md) | Converts a managed array of System.Int32 to a Java array of int. |
| [ToLongArray](AndroidJNI.ToLongArray.md) | Converts a managed array of System.Int64 to a Java array of long. |
| [ToObjectArray](AndroidJNI.ToObjectArray.md) | Converts a managed array of System.IntPtr, representing Java objects, to a Java array of java.lang.Object. |
| [ToReflectedField](AndroidJNI.ToReflectedField.md) | Converts a field ID derived from cls to a java.lang.reflect.Field object. |
| [ToReflectedMethod](AndroidJNI.ToReflectedMethod.md) | Converts a method ID derived from clazz to a java.lang.reflect.Method or java.lang.reflect.Constructor object. |
| [ToSByteArray](AndroidJNI.ToSByteArray.md) | Converts a managed array of System.SByte to a Java array of byte. |
| [ToShortArray](AndroidJNI.ToShortArray.md) | Converts a managed array of System.Int16 to a Java array of short. |
| [UnregisterNatives](AndroidJNI.UnregisterNatives.md) | Unregisters native methods of a class. The class goes back to the state before it was linked or registered with its native method functions. |
