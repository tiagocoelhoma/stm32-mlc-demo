#include "mlc_8.h"
/*
void MLC_Load_Config(void)
{
    const struct mems_conf_op_list *conf = &mlc_8_confs[0];

    for(uint32_t i = 0; i < conf->len; i++)
    {
        struct mems_conf_op op = conf->list[i];

        switch(op.type)
        {
            case MEMS_CONF_OP_TYPE_WRITE:
                lsm_write(op.address, op.data);
                HAL_Delay(1);
                break;

            case MEMS_CONF_OP_TYPE_DELAY:
                HAL_Delay(op.data);
                break;

            default:
                break;
        }
    }
}*/
