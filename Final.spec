# -*- mode: python ; coding: utf-8 -*-
added_files = [
                ('/home/faithf/Documents/Final/maps/*.tmx', 'maps'),
                ('/home/faithf/Documents/Final/music/*.mp3', 'music'),
                ('/home/faithf/Documents/Final/sounds/*.ogg', 'sounds'),
                ('/home/faithf/Documents/Final/sprites/*.png', 'sprites'),
                ('/home/faithf/Documents/Final/fonts/*.ttf', 'fonts')
                ]

a = Analysis(
    ['Final.py'],
    pathex=['/home/faithf/Documents/Final/.venv/lib/python3.14/site-packages', 
            '/home/faithf/Documents/Final/.venv/lib64/python3.14/site-packages'],
    binaries=[],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Final',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
