import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers
from kmk.modules.modtap import ModTap
from kmk.extensions.media_keys import MediaKeys

keyboard = KMKKeyboard()

keyboard.col_pins = (
    board.GP4,  board.GP5,  board.GP6,  board.GP7,
    board.GP8,  board.GP9,  board.GP10, board.GP11,
    board.GP12, board.GP13, board.GP14, board.GP15,
)
keyboard.row_pins = (
    board.GP0,
    board.GP1,
    board.GP2,
    board.GP3,
)

keyboard.diode_orientation = DiodeOrientation.COL2ROW

keyboard.modules.append(Layers())
keyboard.modules.append(ModTap())
keyboard.extensions.append(MediaKeys())

BASE  = 0
LOWER = 1
RAISE = 2
ADJUST = 3

_______ = KC.TRNS
XXXXXXX = KC.NO

CTL_ESC = KC.MT(KC.ESC,  KC.LCTL)
SFT_ENT = KC.MT(KC.ENT,  KC.LSFT)
LWR_SPC = KC.LT(LOWER,   KC.SPC)
RSE_SPC = KC.LT(RAISE,   KC.SPC)

keyboard.keymap = [

    [
        KC.TAB,   KC.Q,    KC.W,    KC.E,    KC.R,    KC.T,    KC.Y,    KC.U,    KC.I,    KC.O,    KC.P,    KC.BSPC,
        CTL_ESC,  KC.A,    KC.S,    KC.D,    KC.F,    KC.G,    KC.H,    KC.J,    KC.K,    KC.L,    KC.SCLN, KC.QUOT,
        KC.LSFT,  KC.Z,    KC.X,    KC.C,    KC.V,    KC.B,    KC.N,    KC.M,    KC.COMM, KC.DOT,  KC.UP,   KC.SLSH,
        KC.LGUI,  KC.LALT, KC.LCTL, KC.MO(LOWER), LWR_SPC, LWR_SPC, RSE_SPC, RSE_SPC, KC.MO(RAISE), KC.LEFT, KC.DOWN, KC.RGHT,
    ],

    [
        KC.TILD, KC.N1,   KC.N2,   KC.N3,   KC.N4,   KC.N5,   KC.N6,   KC.N7,   KC.N8,   KC.N9,   KC.N0,   KC.DEL,
        _______, KC.EXLM, KC.AT,   KC.HASH, KC.DLR,  KC.PERC, KC.CIRC, KC.AMPR, KC.ASTR, KC.LPRN, KC.RPRN, KC.PIPE,
        _______, KC.MINS, KC.EQL,  KC.LBRC, KC.RBRC, KC.BSLS, KC.UNDS, KC.PLUS, KC.LCBR, KC.RCBR, _______, KC.ENT,
        _______, _______, _______, _______, _______, _______, _______, _______, KC.MO(ADJUST), _______, _______, _______,
    ],

    [
        KC.GRV,  KC.F1,   KC.F2,   KC.F3,   KC.F4,   KC.F5,   KC.F6,   KC.F7,   KC.F8,   KC.F9,   KC.F10,  KC.DEL,
        _______, KC.F11,  KC.F12,  _______, _______, _______, KC.LEFT, KC.DOWN, KC.UP,   KC.RGHT, KC.PGUP, KC.END,
        _______, _______, _______, _______, _______, _______, KC.HOME, KC.PGDN, _______, _______, _______, KC.ENT,
        _______, _______, _______, KC.MO(ADJUST), _______, _______, _______, _______, _______, _______, _______, _______,
    ],

    [
        XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, KC.RESET,
        XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, KC.MPRV, KC.VOLD, KC.VOLU, KC.MNXT, XXXXXXX, XXXXXXX,
        XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, KC.MUTE, KC.MPLY, XXXXXXX, XXXXXXX, XXXXXXX,
        _______, _______, _______, _______, _______, _______, _______, _______, _______, _______, _______, _______,
    ],
]

if __name__ == "__main__":
    keyboard.go()