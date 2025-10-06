import asyncio
from opcua_client import OPCUAClient
from business_logic import SubHandler

SERVER_URL = "opc.tcp://127.0.0.1:4841"

async def main():
    opcua = OPCUAClient(SERVER_URL)
    await opcua.connect()

    try:
        # Navigate to PLC_PRG without worrying about namespace indexes
        plc_prg = await opcua.get_node_path(["DBridge_Data", "DBridge_Doosan", "PLC_PRG"])

        robot_state = await opcua.find_child_by_name(plc_prg, "doosan_state")
        bool0_input_node = await opcua.find_child_by_name(plc_prg, "boolInput0")
        bool1_input_node = await opcua.find_child_by_name(plc_prg, "boolInput1")
        bool2_input_node = await opcua.find_child_by_name(plc_prg, "boolInput2")
        bool0_output_node = await opcua.find_child_by_name(plc_prg, "boolOutput0")
        bool1_output_node = await opcua.find_child_by_name(plc_prg, "boolOutput1")
        bool2_output_node = await opcua.find_child_by_name(plc_prg, "boolOutput2")
        float0_input_node = await opcua.find_child_by_name(plc_prg, "floatInput0")
        float1_input_node = await opcua.find_child_by_name(plc_prg, "floatInput1")
        float2_input_node = await opcua.find_child_by_name(plc_prg, "floatInput2")
        float0_output_node = await opcua.find_child_by_name(plc_prg, "floatOutput0")
        float1_output_node = await opcua.find_child_by_name(plc_prg, "floatOutput1")
        float2_output_node = await opcua.find_child_by_name(plc_prg, "floatOutput2")
        int0_input_node = await opcua.find_child_by_name(plc_prg, "intInput0")
        int1_input_node = await opcua.find_child_by_name(plc_prg, "intInput1")
        int2_input_node = await opcua.find_child_by_name(plc_prg, "intInput2")
        int0_output_node = await opcua.find_child_by_name(plc_prg, "intOutput0")
        int1_output_node = await opcua.find_child_by_name(plc_prg, "intOutput1")
        int2_output_node = await opcua.find_child_by_name(plc_prg, "intOutput2")
        wago_digital_out3_node = await opcua.find_child_by_name(plc_prg, "wagoDigitalOut3")
        wago_digital_out4_node = await opcua.find_child_by_name(plc_prg, "wagoDigitalOut4")
        wago_digital_out5_node = await opcua.find_child_by_name(plc_prg, "wagoDigitalOut5")
        wago_digital_out6_node = await opcua.find_child_by_name(plc_prg, "wagoDigitalOut6")
        wago_digital_out7_node = await opcua.find_child_by_name(plc_prg, "wagoDigitalOut7")
        wago_digital_out8_node = await opcua.find_child_by_name(plc_prg, "wagoDigitalOut8")
        wago_digital_out9_node = await opcua.find_child_by_name(plc_prg, "wagoDigitalOut9")
        wago_digital_out10_node = await opcua.find_child_by_name(plc_prg, "wagoDigitalOut10")

        db_millutensil = await opcua.get_node_path(["DBridge_Data", "DBridge_Millutensil"])
        pl_hmi_aria = await opcua.get_node_path(["PL_HMI_ARIA"], parent=db_millutensil)
        children = await pl_hmi_aria.get_children()
        print("DBridge_Millutensil children:", children)
        lower_door_3_node = await opcua.find_child_by_name(pl_hmi_aria, "ABB_PORTA_3")
        lift_door_3_node = await opcua.find_child_by_name(pl_hmi_aria, "ALZA_PORTA_3")

        # Example writes
        await opcua.write(bool0_output_node, True)
        await opcua.read(bool0_input_node)
        # await opcua.write(float0_output_node, 123.456)
        await opcua.write(wago_digital_out10_node, True)

        state = await opcua.read(robot_state)
        
        await opcua.write(lift_door_3_node, False)
        await opcua.write(lower_door_3_node, False)
        print("doosan_state =", state)
    finally:
        await opcua.disconnect()


if __name__ == "__main__":
    asyncio.run(main())