
type AlertProps = {
    message: string;
    type: "success" | "error" | "warning" | "info";
    onClose: () => void;
};

function Alert({ message, type, onClose }: AlertProps) {
    return (
        <div className={`alert alert-${type}`}>
            <p>{message}</p>
            <button onClick={onClose}>×</button>
        </div>
    );
}

export default Alert;
