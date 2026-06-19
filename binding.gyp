{
  "targets": [{
    "target_name": "fuse",
    "include_dirs": [
      "<!(node -e \"require('napi-macros')\")",
      "<!(node -e \"require('fuse-shared-library/include')\")",
    ],
    "libraries": [
      "<!(node -e \"require('fuse-shared-library/lib')\")",
    ],
    "sources": [
      "fuse-native-bun.c"
    ],
    'xcode_settings': {
      'OTHER_CFLAGS': [
        '-g',
        '-O3',
        '-Wall'
      ],
      'OTHER_LDFLAGS': ['-lpthread']
    },
    'cflags': [
      '-g',
      '-O3',
      '-Wall'
    ],
    'ldflags': [
      "-Wl,-rpath,'$$ORIGIN'",
      '-lpthread'
    ],
  }, {
    "target_name": "postinstall",
    "type": "none",
    "dependencies": ["fuse"],
    "copies": [{
      "destination": "build/Release",
      "files": [ "<!(node -e \"require('fuse-shared-library/lib')\")" ],
    }],
    "conditions": [
      ["OS=='linux'", {
        "actions": [{
          "action_name": "create_libfuse_soname",
          "message": "Linking libfuse.so.2 -> libfuse.so (the SONAME the addon requires)",
          "inputs": [ "<!(node -e \"require('fuse-shared-library/lib')\")" ],
          "outputs": [ "build/Release/libfuse.so.2" ],
          "action": [
            "node",
            "-e",
            "const fs=require('fs'),p='build/Release/libfuse.so.2';try{fs.symlinkSync('libfuse.so',p)}catch(e){if(e.code!=='EEXIST')throw e}"
          ]
        }]
      }]
    ]
  }]
}
