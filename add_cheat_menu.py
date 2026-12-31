#!/usr/bin/env python3
"""
Red Faction (Nokia N-Gage, retail 1.19) - Cheat menu
by RazvanG - https://github.com/razvang-dev

Adds Cheats to the pause menu: God Mode, Infinite Ammo, Show FPS,
All Weapons, Health + Armor, and every level, with one the game never uses.
Needs Python 3.8 or newer and your own dump of the game. Nothing else to install.

  python add_cheat_menu.py DUMP [-o OUTPUT.zip]

DUMP is a .zip or a folder. It is only read, never changed.
"""
import argparse,hashlib,os,struct,sys,zipfile

APP='system/apps/6r09/6r09.app'
ORIGINAL='a8dd91e2309ff4462974f7345866cbdbb365c62f35b0c33a9ee3c4f21a65987c'
RESULT='eb42124633e558f0ebba0c856aaf0b281a34a6cce161ab083488658170d26200'
BASE=0x10000000;CODE=0x7c
PATCHES=[  # address, original word, new word
    (0x10042734, 0xe2833001, 0xea031267),  # after level 30: go on with level 18
    (0x10045de4, 0xe59a00b8, 0xea0303fe),  # pause menu: draw the Cheats page instead
    (0x100461b8, 0xea00011a, 0xea0302f8),  # pause menu: draw Cheats in the list
    (0x100468b4, 0xe3a03003, 0xea03012d),  # pause menu: one more line
    (0x10046714, 0xe59a3070, 0xea0301f9),  # FPS display: use the switch, hide it on the Cheats page
    (0x10046ff0, 0xe59f3020, 0xea02ffd7),  # pause menu: keys
    (0x10055b9c, 0xe595333c, 0xea02c551),  # player, every frame: God Mode and Infinite Ammo
    (0x100fb704, 0x30305f6c, 0x36305f6c),  # level 30: level_06d.xff instead of the missing level_00.xff
    (0x100fb708, 0x6666782e, 0x66782e64),  # level 30: level_06d.xff instead of the missing level_00.xff
    (0x100fb70c, 0x00000000, 0x00000066),  # level 30: level_06d.xff instead of the missing level_00.xff
]
NEW=bytes.fromhex('''
0030a0e37130c4e5040000eb0330a0e301308302a83084e50120a0e3cafefcea243094e5243093e5000053e31eff2fe10431
9ae5000053e30c00001aa8309ae5040053e30900001a2d70a0e3a4309ae5040053e33860a0e33060a003030c8fe2a80080e2
0000000a0c0080e24f0000eb10fefcea7130dae5000053e3b8009a054900000a015043e21070a0e33860a0e3030c8fe28800
80e2440000eb0040a0e30472a0e1287087e2050054e10300001a0460a0e3030c8fe26c0080e23b0000eb0e60a0e3030c8fe2
980080e2040280e0360000eb030054e30c00002a8860a0e3020054e37030da057330da15012084120310a011023001100000
53e3030c8fe2280080e20000001a040080e2270000eb014084e2060054e3e0ffff3a7240dae5012084e298008de2031c8fe2
041081e2d6b6fdeb8860a0e37870a0e398008de21a0000eb1d0054e3020c8fe2e80080e20500000a24309ae5853e83e20830
83e2040193e7000050e30200000a0e60a0e38870a0e30d0000eb2460a0e3b470a0e3020c8fe2c80080e2080000ebc9fdfcea
7030dae57120dae5000052e38c209a15000052130030a013fefdfceab1fbfcea00008de50030a0e304308de50c308de57f30
a0e308308de50910a0e10620a0e10730a0e144009ae518c090e508c09ce51cff2fe1903095e5000053e31100001a7160d5e5
000056e31100001a7d3f44e2060053e3cd0054130a00001aa43095e5040053e30700001a243095e5023b83e25030d3e51d00
53e30030a0837230c5e50160a0e3100000ea7d3fa0e3013083e20f00fdeacf0054e30060a0030a00000a7d3f44e2020053e3
0200001a016056e20660a003040000ea030053e30400001a016086e2060056e30160a0837160c5e5c500fdea010053e30800
009a060053e3cd0054131d00001a060056e32400000a040056e31700000a050056e31800000a060056e30900000a030056e3
7030d505013023027030c505ecffff0a0f00008a7330d5e5063023e07330c5e5e7ffffea7220d5e5000053e3012082120120
42021d0052e30020a0c3000052e31d20a0b37220c5e5ddffffea280095e5fd37fdeb7d01fdea280095e51937a0e33c3380e5
403380e51c2390e5020052e344338005d2ffffea203095e5b40093e57210d5e58109fdeb240095e50510a0e3ddedfceb2820
95e50130a0e31c3482e50030a0e37130c5e5b000fdea1d0053e31030a003013083e293edfcea201395e5000051e3b8109115
000051131d00000a242091e5242092e5000052e31900001a7320d1e5010012e30800000a3c3395e5400395e500c093e10400
000a1907a0e33c0385e51c3395e5020053e344038505020012e30b00000a1c3395e5000053e30800001ad40395e5371e85e2
000191e7000050e30300000a9c3090e534c093e50fe0a0e11cff2fe13c3395e5883afdea3e20436865617473203c00004368
65617473000043686561747300003e000000596573004e6f0000256400004d65646963616c20526573656172636820283664
29000000352073656c65637420202037206261636b000000476f64204d6f64650000000000000000496e66696e6974652041
6d6d6f00000053686f77204650530000000000000000416c6c20576561706f6e7300000000004865616c7468202b2041726d
6f7200004c6576656c0000000000000000000000
''')

def patch(data):
    digest=hashlib.sha256(data).hexdigest()
    if digest==RESULT:sys.exit('This copy already has the cheat menu.')
    if digest!=ORIGINAL:sys.exit('6r09.app is not the one from retail 1.19, or it is modified.')
    d=bytearray(data)
    for a,old,new in PATCHES:
        if struct.unpack_from('<I',d,CODE+a-BASE)[0]!=old:sys.exit(f'Unexpected code at {a:#x}')
        struct.pack_into('<I',d,CODE+a-BASE,new)
    size,=struct.unpack_from('<I',d,0x30)
    d[CODE+size:CODE+size]=NEW                  # new code after the old
    for o in (0x30,0x6c,0x70):                  # code size, start of the imports, start of the relocations
        struct.pack_into('<I',d,o,struct.unpack_from('<I',d,o)[0]+len(NEW))
    size+=len(NEW)                              # checksum of the code
    struct.pack_into('<I',d,0x18,sum(struct.unpack_from(f'<{size//4}I',d,CODE))&0xffffffff)
    if hashlib.sha256(d).hexdigest()!=RESULT:sys.exit('Unexpected result.')
    return bytes(d)

def dump_files(src):
    if os.path.isdir(src):
        for folder,_,names in os.walk(src):
            for n in sorted(names):
                p=os.path.join(folder,n)
                with open(p,'rb') as f:yield os.path.relpath(p,src).replace(os.sep,'/'),f.read()
    else:
        with zipfile.ZipFile(src) as z:
            for i in z.infolist():
                if not i.is_dir():yield i.filename,z.read(i)

def main():
    ap=argparse.ArgumentParser(description='Cheat menu for Red Faction on N-Gage.')
    ap.add_argument('dump');ap.add_argument('-o','--output');a=ap.parse_args()
    src=os.path.normpath(a.dump)
    if not os.path.isdir(src) and not zipfile.is_zipfile(src):sys.exit('The dump must be a .zip or a folder.')
    out=a.output or (src[:-4] if src.lower().endswith('.zip') else src)+' (Cheat Menu).zip'
    if os.path.abspath(out)==os.path.abspath(src):sys.exit('The output cannot be the dump itself.')
    files=list(dump_files(src));hits=[n for n,_ in files if ('/'+n.lower()).endswith('/'+APP)]
    if len(hits)!=1:sys.exit('There must be exactly one '+APP+' in the dump.')
    files=[(n,patch(d) if n==hits[0] else d) for n,d in files]
    part=out+'.part'
    try:
        with zipfile.ZipFile(part,'w',zipfile.ZIP_DEFLATED) as z:
            for n,d in files:z.writestr(n,d)
        os.replace(part,out)
    except BaseException:
        if os.path.exists(part):os.remove(part)
        raise
    print('Done:',out)

if __name__=='__main__':main()

# Source of the new code (ARM), placed at 0x10106d70. It needs no relocations.
#
# open:
#  mov r3, #0
#  strb r3, [r4, #0x71]
#  bl single
#  mov r3, #3
#  addeq r3, r3, #1
#  str r3, [r4, #0xa8]
#  mov r2, #1
#  b #0x100468bc
# single:
#  ldr r3, [r4, #0x24]
#  ldr r3, [r3, #0x24]
#  cmp r3, #0
#  bx lr
# label:
#  ldr r3, [sl, #0x104]
#  cmp r3, #0
#  bne l_done
#  ldr r3, [sl, #0xa8]
#  cmp r3, #4
#  bne l_done
#  mov r7, #45
#  ldr r3, [sl, #0xa4]
#  cmp r3, #4
#  mov r6, #56
#  moveq r6, #48
#  adrl r0, t_cheats
#  beq l_text
#  add r0, r0, #12
# l_text:
#  bl text
# l_done:
#  b #0x10046628
# page:
#  ldrb r3, [sl, #0x71]
#  cmp r3, #0
#  ldreq r0, [sl, #0xb8]
#  beq p_back
#  sub r5, r3, #1
#  mov r7, #16
#  mov r6, #56
#  adrl r0, t_title
#  bl text
#  mov r4, #0
# p_next:
#  lsl r7, r4, #4
#  add r7, r7, #40
#  cmp r4, r5
#  bne p_name
#  mov r6, #4
#  adrl r0, t_cursor
#  bl text
# p_name:
#  mov r6, #14
#  adrl r0, t_names
#  add r0, r0, r4, lsl #4
#  bl text
#  cmp r4, #3
#  bhs p_step
#  mov r6, #136
#  cmp r4, #2
#  ldrbeq r3, [sl, #0x70]
#  ldrbne r3, [sl, #0x73]
#  addne r2, r4, #1
#  movne r1, r3
#  andne r3, r1, r2
#  cmp r3, #0
#  adrl r0, t_yes
#  bne p_value
#  add r0, r0, #4
# p_value:
#  bl text
# p_step:
#  add r4, r4, #1
#  cmp r4, #6
#  blo p_next
#  ldrb r4, [sl, #0x72]           @ level
#  add r2, r4, #1
#  add r0, sp, #0x98
#  adrl r1, t_number
#  bl #0x10074a00                 @ sprintf
#  mov r6, #136
#  mov r7, #120
#  add r0, sp, #0x98
#  bl text
#  cmp r4, #29
#  adrl r0, t_lost
#  beq p_level
#  ldr r3, [sl, #0x24]
#  add r3, r3, #0x850
#  add r3, r3, #8
#  ldr r0, [r3, r4, lsl #2]
#  cmp r0, #0
#  beq p_hint
# p_level:
#  mov r6, #14
#  mov r7, #136
#  bl text
# p_hint:
#  mov r6, #36
#  mov r7, #180
#  adrl r0, t_hint
#  bl text
#  b #0x10046628
# fps:
#  ldrb r3, [sl, #0x70]
#  ldrb r2, [sl, #0x71]
#  cmp r2, #0
#  ldrne r2, [sl, #0x8c]
#  cmpne r2, #0
#  movne r3, #0
#  b #0x10046718
# p_back:
#  b #0x10045de8
# text:
#  str r0, [sp]
#  mov r3, #0
#  str r3, [sp, #4]
#  str r3, [sp, #0xc]
#  mov r3, #0x7f
#  str r3, [sp, #8]
#  mov r1, sb
#  mov r2, r6
#  mov r3, r7
#  ldr r0, [sl, #0x44]
#  ldr ip, [r0, #0x18]
#  ldr ip, [ip, #8]
#  bx ip
# keys:
#  ldr r3, [r5, #0x90]
#  cmp r3, #0
#  bne k_game
#  ldrb r6, [r5, #0x71]
#  cmp r6, #0
#  bne k_page
#  sub r3, r4, #0x1f4
#  cmp r3, #6
#  cmpne r4, #0xcd
#  bne k_game
#  ldr r3, [r5, #0xa4]
#  cmp r3, #4
#  bne k_game
#  ldr r3, [r5, #0x24]
#  add r3, r3, #0x800
#  ldrb r3, [r3, #0x50]
#  cmp r3, #29
#  movhi r3, #0
#  strb r3, [r5, #0x72]
#  mov r6, #1
#  b k_save
# k_game:
#  mov r3, #0x1f4
#  add r3, r3, #1
#  b #0x10046ff4
# k_page:
#  cmp r4, #0xcf
#  moveq r6, #0
#  beq k_save
#  sub r3, r4, #0x1f4
#  cmp r3, #2
#  bne k_down
#  subs r6, r6, #1
#  moveq r6, #6
#  b k_save
# k_down:
#  cmp r3, #3
#  bne k_use
#  add r6, r6, #1
#  cmp r6, #6
#  movhi r6, #1
# k_save:
#  strb r6, [r5, #0x71]
# k_sound:
#  b #0x1004730c
# k_use:
#  cmp r3, #1
#  bls k_change
#  cmp r3, #6
#  cmpne r4, #0xcd
#  bne k_none
#  cmp r6, #6
#  beq k_level
#  cmp r6, #4
#  beq k_weapons
#  cmp r6, #5
#  beq k_health
# k_change:
#  cmp r6, #6
#  beq k_number
#  cmp r6, #3
#  ldrbeq r3, [r5, #0x70]
#  eoreq r3, r3, #1
#  strbeq r3, [r5, #0x70]
#  beq k_sound
#  bhi k_none
#  ldrb r3, [r5, #0x73]
#  eor r3, r3, r6
#  strb r3, [r5, #0x73]
#  b k_sound
# k_number:
#  ldrb r2, [r5, #0x72]
#  cmp r3, #0
#  addne r2, r2, #1
#  subeq r2, r2, #1
#  cmp r2, #29
#  movgt r2, #0
#  cmp r2, #0
#  movlt r2, #29
#  strb r2, [r5, #0x72]
#  b k_sound
# k_weapons:
#  ldr r0, [r5, #0x28]
#  bl #0x10055078                 @ the function of code 37427
# k_none:
#  b #0x1004767c
# k_health:
#  ldr r0, [r5, #0x28]
#  mov r3, #0x640000
#  str r3, [r0, #0x33c]
#  str r3, [r0, #0x340]
#  ldr r2, [r0, #0x31c]
#  cmp r2, #2
#  streq r3, [r0, #0x344]
#  b k_sound
# k_level:
#  ldr r3, [r5, #0x20]
#  ldr r0, [r3, #0xb4]
#  ldrb r1, [r5, #0x72]
#  bl #0x100496bc                 @ choose the level
#  ldr r0, [r5, #0x24]
#  mov r1, #5
#  bl #0x10042838                 @ keep weapons, health and armor
#  ldr r2, [r5, #0x28]
#  mov r3, #1
#  str r3, [r2, #0x41c]           @ level finished: load the next one
#  mov r3, #0
#  strb r3, [r5, #0x71]
#  b #0x1004739c
# next:
#  cmp r3, #29
#  moveq r3, #16                  @ level 17 is the final version, go on with 18
#  add r3, r3, #1
#  b #0x10042738
# player:
#  ldr r1, [r5, #0x320]
#  cmp r1, #0
#  ldrne r1, [r1, #0xb8]
#  cmpne r1, #0
#  beq h_done
#  ldr r2, [r1, #0x24]
#  ldr r2, [r2, #0x24]
#  cmp r2, #0
#  bne h_done
#  ldrb r2, [r1, #0x73]           @ bit 0: God Mode, bit 1: Infinite Ammo
#  tst r2, #1
#  beq h_ammo
#  ldr r3, [r5, #0x33c]
#  ldr r0, [r5, #0x340]
#  orrs ip, r3, r0                @ both 0: fell into a pit, let the player die
#  beq h_ammo
#  mov r0, #0x640000
#  str r0, [r5, #0x33c]
#  ldr r3, [r5, #0x31c]
#  cmp r3, #2
#  streq r0, [r5, #0x344]
# h_ammo:
#  tst r2, #2
#  beq h_done
#  ldr r3, [r5, #0x31c]
#  cmp r3, #0
#  bne h_done
#  ldr r0, [r5, #0x3d4]
#  add r1, r5, #0x370
#  ldr r0, [r1, r0, lsl #2]
#  cmp r0, #0
#  beq h_done
#  ldr r3, [r0, #0x9c]
#  ldr ip, [r3, #0x34]            @ fill up this weapon
#  mov lr, pc
#  bx ip
# h_done:
#  ldr r3, [r5, #0x33c]
#  b #0x10055ba0
# t_cheats: "> Cheats <", "Cheats"  @ 12 bytes each
# t_title: "Cheats"
# t_cursor: ">"
# t_yes: "Yes", "No"
# t_number: "%d"
# t_lost: "Medical Research (6d)"
# t_hint: "5 select   7 back"
# t_names: "God Mode", "Infinite Ammo", "Show FPS", "All Weapons", "Health + Armor", "Level"  @ 16 bytes each
