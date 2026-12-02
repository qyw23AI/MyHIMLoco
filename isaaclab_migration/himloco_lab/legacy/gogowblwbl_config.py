"""HIMLoco walking and crouching tasks for gogowblwbl."""

from .wblwbl_dog_v1.wblwbl_dog_v1_config import WblwblDogV1Cfg, WblwblDogV1CfgPPO
from .wblwbl_dog_v1.wblwbl_dog_v1_crouch_config import WblwblDogV1CrouchCfg, WblwblDogV1CrouchCfgPPO


class GogowblwblCfg(WblwblDogV1Cfg):
    class init_state(WblwblDogV1Cfg.init_state):
        pos = [0.0, 0.0, 0.33]

    class asset(WblwblDogV1Cfg.asset):
        file = "{LEGGED_GYM_ROOT_DIR}/resources/robots/gogowblwbl/urdf/gogowblwbl.urdf"
        name = "gogowblwbl"


class GogowblwblCfgPPO(WblwblDogV1CfgPPO):
    class runner(WblwblDogV1CfgPPO.runner):
        experiment_name = "gogowblwbl"


class GogowblwblCrouchCfg(WblwblDogV1CrouchCfg):
    init_state = GogowblwblCfg.init_state
    asset = GogowblwblCfg.asset


class GogowblwblCrouchCfgPPO(WblwblDogV1CrouchCfgPPO):
    class runner(WblwblDogV1CrouchCfgPPO.runner):
        experiment_name = "gogowblwbl_crouch"
